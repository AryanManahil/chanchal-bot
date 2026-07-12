class Bot:
    def __init__(self):
        self.id = 1
        self.user_id = 1
        self.symbol = "EURUSD"
        self.timeframe = "M15"
        self.risk_percent = 1
        self.stop_loss_pips = 30
        self.take_profit_pips = 60


def get_bot_by_id(bot_id: int):
    # TEMP MOCK (production later DB replace)
    return Bot()