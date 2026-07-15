from threading import Lock

from loguru import logger

from app.services.bot_controller import BotController
from app.services.trading_engine import TradingEngine


class BotManager:
    """
    Runtime Bot Manager

    Responsible for:
        - Starting bots
        - Stopping bots
        - Restarting bots
        - Tracking running controllers
    """

    def __init__(self):

        self.engine = TradingEngine()

        # bot_id -> BotController
        self.controllers: dict[int, BotController] = {}

        self._lock = Lock()

    # =====================================================
    # START BOT
    # =====================================================

    def start(self, bot):

        with self._lock:

            controller = self.controllers.get(bot.id)

            if controller and controller.is_running():

                logger.warning(
                    f"Bot {bot.id} already running."
                )

                return {
                    "status": "already_running",
                    "bot_id": bot.id,
                }

            controller = BotController(
                engine=self.engine,
                bot_id=bot.id,
            )

            self.controllers[bot.id] = controller

            controller.start()

            logger.success(
                f"Bot {bot.id} started."
            )

            return {
                "status": "started",
                "bot_id": bot.id,
            }

    # =====================================================
    # STOP BOT
    # =====================================================

    def stop(self, bot_id: int):

        with self._lock:

            controller = self.controllers.get(bot_id)

            if controller is None:

                logger.warning(
                    f"Bot {bot_id} is not running."
                )

                return {
                    "status": "not_running",
                    "bot_id": bot_id,
                }

            controller.stop()

            self.controllers.pop(bot_id, None)

            logger.success(
                f"Bot {bot_id} stopped."
            )

            return {
                "status": "stopped",
                "bot_id": bot_id,
            }

    # =====================================================
    # RESTART BOT
    # =====================================================

    def restart(self, bot):

        logger.info(
            f"Restarting Bot {bot.id}"
        )

        self.stop(bot.id)

        return self.start(bot)

    # =====================================================
    # GET CONTROLLER
    # =====================================================

    def get_controller(
        self,
        bot_id: int,
    ) -> BotController | None:

        return self.controllers.get(bot_id)

    # =====================================================
    # IS RUNNING
    # =====================================================

    def is_running(
        self,
        bot_id: int,
    ) -> bool:

        controller = self.get_controller(bot_id)

        if controller is None:
            return False

        return controller.is_running()

    # =====================================================
    # STOP ALL
    # =====================================================

    def stop_all(self):

        with self._lock:

            bot_ids = list(self.controllers.keys())

            for bot_id in bot_ids:

                controller = self.controllers.get(bot_id)

                if controller:
                    controller.stop()

            self.controllers.clear()

            logger.success(
                "All bots stopped."
            )

    # =====================================================
    # STATUS
    # =====================================================

    def status(self):

        with self._lock:

            running = []

            for bot_id, controller in self.controllers.items():

                if controller.is_running():
                    running.append(bot_id)

            return {
                "running_bots": running,
                "count": len(running),
            }


# =====================================================
# GLOBAL INSTANCE
# =====================================================

bot_manager = BotManager()