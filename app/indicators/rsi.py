import pandas as pd


class RSIIndicator:

    PERIOD = 14

    OVERBOUGHT = 70
    OVERSOLD = 30

    # ==========================================
    # CALCULATE RSI
    # ==========================================

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        period: int = PERIOD,
    ) -> pd.Series:

        delta = df["close"].diff()

        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(period).mean()
        avg_loss = loss.rolling(period).mean()

        rs = avg_gain / avg_loss.replace(0, 0.000001)

        return 100 - (100 / (1 + rs))

    # ==========================================
    # SIGNAL
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
    ) -> str:

        if len(df) < cls.PERIOD + 2:
            return "HOLD"

        rsi = cls.calculate(df)

        prev = rsi.iloc[-2]
        curr = rsi.iloc[-1]

        # Oversold → BUY
        if prev <= cls.OVERSOLD and curr > cls.OVERSOLD:
            return "BUY"

        # Overbought → SELL
        if prev >= cls.OVERBOUGHT and curr < cls.OVERBOUGHT:
            return "SELL"

        return "HOLD"