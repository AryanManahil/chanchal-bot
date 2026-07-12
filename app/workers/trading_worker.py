import asyncio
from loguru import logger

from app.services.bot_registry import bot_registry
from app.services.trading_engine import TradingEngine


class TradingWorker:

    def __init__(self):
        self.engine = TradingEngine()
        self.running = True

    async def start(self, interval: int = 60):

        logger.info("🚀 Trading Worker Started")

        while self.running:

            try:
                bots = bot_registry.get_active_bots()

                for bot in bots:
                    result = self.engine.run_cycle(bot.user_id, bot.symbol)
                    logger.info(f"[{bot.user_id}:{bot.symbol}] {result}")

            except Exception as e:
                logger.error(f"Worker error: {e}")

            await asyncio.sleep(interval)


worker = TradingWorker()