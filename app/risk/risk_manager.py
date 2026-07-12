import MetaTrader5 as mt5


class RiskManager:

    def __init__(self, risk_percent=1.0, max_daily_loss_percent=3.0, max_trades=3):
        self.risk_percent = risk_percent
        self.max_daily_loss_percent = max_daily_loss_percent
        self.max_trades = max_trades

    # -----------------------------
    # ACCOUNT INFO
    # -----------------------------
    def get_account_info(self):
        account = mt5.account_info()

        if account is None:
            return None

        return {
            "balance": account.balance,
            "equity": account.equity,
            "profit": account.profit
        }

    # -----------------------------
    # LOT SIZE CALCULATION (FIXED)
    # -----------------------------
    def calculate_lot_size(self, balance, risk_percent=None, stop_loss_pips=30):

        if risk_percent is None:
            risk_percent = self.risk_percent

        risk_amount = balance * (risk_percent / 100)

        pip_value = 10  # simplified FX model (upgrade later per symbol)

        if stop_loss_pips <= 0:
            return 0.01

        lot = risk_amount / (stop_loss_pips * pip_value)

        return round(max(lot, 0.01), 2)

    # -----------------------------
    # DAILY LOSS CHECK
    # -----------------------------
    def is_daily_loss_allowed(self):

        account = self.get_account_info()

        if account is None:
            return False

        balance = account["balance"]
        equity = account["equity"]

        loss = balance - equity
        loss_percent = (loss / balance) * 100

        return loss_percent < self.max_daily_loss_percent

    # -----------------------------
    # TRADE LIMIT CHECK
    # -----------------------------
    def can_open_trade(self, current_open_trades):

        return current_open_trades < self.max_trades