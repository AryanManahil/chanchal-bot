import pandas as pd


class EMARsiStrategy:

    def __init__(self, ema_fast=20, ema_slow=50, rsi_period=14):
        self.ema_fast = ema_fast
        self.ema_slow = ema_slow
        self.rsi_period = rsi_period

    def calculate_rsi(self, df, period=14):
        delta = df["close"].diff()

        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()

        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))

        return rsi

    def generate_signal(self, df):
        """
        Returns: BUY / SELL / HOLD
        """

        if len(df) < 60:
            return "HOLD"

        df = df.copy()

        # EMA calculation
        df["ema_fast"] = df["close"].ewm(span=self.ema_fast).mean()
        df["ema_slow"] = df["close"].ewm(span=self.ema_slow).mean()

        # RSI calculation
        df["rsi"] = self.calculate_rsi(df, self.rsi_period)

        latest = df.iloc[-1]

        ema_fast = latest["ema_fast"]
        ema_slow = latest["ema_slow"]
        rsi = latest["rsi"]

        # BUY CONDITION
        if ema_fast > ema_slow and 50 < rsi < 70:
            return "BUY"

        # SELL CONDITION
        if ema_fast < ema_slow and 30 < rsi < 50:
            return "SELL"

        return "HOLD"