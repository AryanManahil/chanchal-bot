import pandas as pd


class SupportResistanceIndicator:

    LOOKBACK = 20

    BREAKOUT_BUFFER = 0.001

    # ==========================================
    # CALCULATE LEVELS
    # ==========================================

    @classmethod
    def calculate(
        cls,
        df: pd.DataFrame,
        lookback: int = LOOKBACK,
    ):

        window = df.tail(lookback)

        support = window["low"].min()

        resistance = window["high"].max()

        return support, resistance

    # ==========================================
    # SIGNAL
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
    ):

        if len(df) < cls.LOOKBACK:
            return "HOLD"

        support, resistance = cls.calculate(df)

        close = df["close"].iloc[-1]

        previous = df["close"].iloc[-2]

        # ============================
        # Breakout BUY
        # ============================

        if (
            previous <= resistance
            and close > resistance * (1 + cls.BREAKOUT_BUFFER)
        ):
            return "BUY"

        # ============================
        # Breakdown SELL
        # ============================

        if (
            previous >= support
            and close < support * (1 - cls.BREAKOUT_BUFFER)
        ):
            return "SELL"

        return "HOLD"