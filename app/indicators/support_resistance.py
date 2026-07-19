import pandas as pd


class SupportResistanceIndicator:

    LOOKBACK = 20
    TOLERANCE = 0.0015  # 0.15%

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
    ) -> str:

        if len(df) < cls.LOOKBACK:
            return "HOLD"

        support, resistance = cls.calculate(df)

        close = df["close"].iloc[-1]

        support_zone = support * (1 + cls.TOLERANCE)
        resistance_zone = resistance * (1 - cls.TOLERANCE)

        # Bounce from support
        if close <= support_zone:
            return "BUY"

        # Rejection from resistance
        if close >= resistance_zone:
            return "SELL"

        return "HOLD"