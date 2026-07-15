import threading
import time
from typing import Optional

from loguru import logger


class BotController:
    """
    Controls one running trading bot.
    """

    DEFAULT_INTERVAL = 5

    def __init__(
        self,
        engine,
        bot_id: int,
        interval: int = DEFAULT_INTERVAL,
    ):
        self.engine = engine
        self.bot_id = bot_id
        self.interval = interval

        self.running = False
        self.thread: Optional[threading.Thread] = None

    # ==========================================================
    # START
    # ==========================================================

    def start(self) -> bool:

        if self.is_running():

            logger.warning(
                f"Bot {self.bot_id} is already running."
            )

            return False

        self.running = True

        self.thread = threading.Thread(
            target=self._loop,
            name=f"Bot-{self.bot_id}",
            daemon=True,
        )

        self.thread.start()

        logger.success(
            f"Trading thread started (Bot {self.bot_id})"
        )

        return True

    # ==========================================================
    # STOP
    # ==========================================================

    def stop(self) -> bool:

        if not self.running:

            logger.warning(
                f"Bot {self.bot_id} already stopped."
            )

            return False

        self.running = False

        if self.thread and self.thread.is_alive():

            self.thread.join(timeout=2)

        logger.success(
            f"Trading thread stopped (Bot {self.bot_id})"
        )

        return True

    # ==========================================================
    # STATUS
    # ==========================================================

    def is_running(self) -> bool:

        return (
            self.running
            and self.thread is not None
            and self.thread.is_alive()
        )

    # ==========================================================
    # LOOP
    # ==========================================================

    def _loop(self):

        logger.info(
            f"Bot {self.bot_id} execution loop started."
        )

        while self.running:

            try:

                result = self.engine.run_cycle(
                    self.bot_id
                )

                if result is None:

                    logger.warning(
                        f"Bot {self.bot_id}: TradingEngine returned None"
                    )

                elif isinstance(result, dict):

                    logger.info(
                        f"""
==================================================
BOT ID     : {self.bot_id}
STATUS     : {result.get("status")}
RESULT
{result}
==================================================
"""
                    )

                else:

                    logger.info(
                        f"Bot {self.bot_id}: {result}"
                    )

            except Exception as e:

                logger.exception(
                    f"""
==================================================
BOT {self.bot_id} CRASHED

{e}
==================================================
"""
                )

            finally:

                time.sleep(self.interval)

        logger.info(
            f"Bot {self.bot_id} execution loop exited."
        )