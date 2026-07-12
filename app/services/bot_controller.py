import threading
import time

class BotController:

    def __init__(self, engine, bot):
        self.engine = engine
        self.bot = bot
        self.running = False
        self.thread = None
        self.last_trade_time = 0

    def start(self):
        if self.running:
            return

        if self.bot is None:
            raise ValueError("Bot is None")

        self.running = True
        self.thread = threading.Thread(target=self._loop)
        self.thread.start()

    def stop(self):
        self.running = False

    def is_running(self):
        return self.running

    def _loop(self):
        while self.running:
            try:
                if self.bot is None:
                    print("Bot missing, stopping...")
                    self.running = False
                    break

                result = self.engine.run_cycle(self.bot)

                time.sleep(5)

            except Exception as e:
                print("Bot error:", e)
                time.sleep(3)