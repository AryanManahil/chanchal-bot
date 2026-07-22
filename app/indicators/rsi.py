import pandas as pd


class RSIIndicator:

    PERIOD = 14

    BULLISH_LEVEL = 55
    BEARISH_LEVEL = 45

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

        if len(df) < cls.PERIOD:
            return "HOLD"

        rsi = cls.calculate(df)

        current = rsi.iloc[-1]

        # Bullish Momentum
        if current >= cls.BULLISH_LEVEL:
            return "BUY"

        # Bearish Momentum
        if current <= cls.BEARISH_LEVEL:
            return "SELL"

        return "HOLD"