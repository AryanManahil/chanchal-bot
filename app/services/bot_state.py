class BotState:
    def __init__(self):
        self._running = False

    def start(self):
        self._running = True

    def stop(self):
        self._running = False

    def is_running(self):
        return self._running


# SINGLE GLOBAL INSTANCE
bot_state = BotState()