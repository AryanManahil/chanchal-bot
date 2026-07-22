import threading
import time
from typing import Optional

from loguru import logger


class BotController:
    """
    Controls one running trading bot instance.

    Responsibility:
    - Start bot thread
    - Stop bot thread
    - Schedule trading cycles

    Trading logic stays inside TradingEngine.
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

        self.thread: Optional[threading.Thread] = None

        self.stop_event = threading.Event()



    # =====================================================
    # START
    # =====================================================

    def start(self) -> bool:


        if self.is_running():

            logger.warning(
                f"Bot {self.bot_id} already running"
            )

            return False



        self.stop_event.clear()



        self.thread = threading.Thread(

            target=self._loop,

            name=f"TradingBot-{self.bot_id}",

            daemon=True,

        )



        self.thread.start()



        logger.success(

            f"""
================================

BOT STARTED

Bot ID : {self.bot_id}

Thread : {self.thread.name}

================================
"""

        )


        return True




    # =====================================================
    # STOP
    # =====================================================

    def stop(self) -> bool:


        if not self.is_running():

            logger.warning(

                f"Bot {self.bot_id} is not running"

            )

            return False



        logger.info(

            f"Stopping bot {self.bot_id}"

        )


        self.stop_event.set()



        if self.thread:

            self.thread.join(
                timeout=10
            )



        logger.success(

            f"Bot {self.bot_id} stopped"

        )


        return True




    # =====================================================
    # STATUS
    # =====================================================

    def is_running(self) -> bool:


        return (

            self.thread is not None

            and self.thread.is_alive()

        )




    # =====================================================
    # MAIN LOOP
    # =====================================================

    def _loop(self):


        logger.info(

            f"Bot {self.bot_id} loop started"

        )



        while not self.stop_event.is_set():


            started = time.time()



            try:


                result = self.engine.run_cycle(

                    self.bot_id

                )



                self._handle_result(
                    result
                )



            except Exception as e:


                logger.exception(

                    f"""
================================

BOT ERROR

Bot ID : {self.bot_id}

Error:
{e}

================================
"""

                )



            finally:


                elapsed = (
                    time.time()
                    -
                    started
                )



                sleep_time = max(

                    0,

                    self.interval - elapsed

                )



                self.stop_event.wait(

                    timeout=sleep_time

                )



        logger.info(

            f"Bot {self.bot_id} loop exited"

        )




    # =====================================================
    # RESULT HANDLER
    # =====================================================

    def _handle_result(
            self,
            result,
    ):


        if result is None:


            logger.debug(

                f"Bot {self.bot_id}: No action"

            )

            return



        if isinstance(result, dict):


            logger.info(

                f"""
================================

BOT RESULT

Bot ID:
{self.bot_id}


Status:
{result.get("status")}


Details:
{result}


================================
"""

            )

            return



        logger.info(

            f"Bot {self.bot_id}: {result}"

        )