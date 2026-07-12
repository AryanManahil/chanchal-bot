from app.services.bot_controller import BotController
from app.services.trading_engine import TradingEngine

class BotManager:

    def __init__(self):
        self.engine = TradingEngine()
        self.controller = None
        self.bot = None

    def start(self, bot):
        if self.controller and self.controller.is_running():
            return {"status": "already_running"}

        self.bot = bot

        self.controller = BotController(
            engine=self.engine,
            bot=bot
        )

        self.controller.start()

        return {"status": "started"}

    def stop(self):
        if self.controller:
            self.controller.stop()

        return {"status": "stopped"}

    def status(self):
        return {
            "running": self.controller.is_running() if self.controller else False,
            "bot": self.bot.symbol if self.bot else None
        }