import pandas as pd


class EMAIndicator:

    FAST_PERIOD = 20
    SLOW_PERIOD = 50

    # ==========================================
    # EMA CALCULATION
    # ==========================================

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        period: int,
    ) -> pd.Series:

        return (
            df["close"]
            .ewm(
                span=period,
                adjust=False,
            )
            .mean()
        )

    # ==========================================
    # SIGNAL
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
    ) -> str:

        if len(df) < cls.SLOW_PERIOD:
            return "HOLD"

        fast = cls.calculate(
            df,
            cls.FAST_PERIOD,
        )

        slow = cls.calculate(
            df,
            cls.SLOW_PERIOD,
        )

        current_fast = fast.iloc[-1]
        current_slow = slow.iloc[-1]

        # Strong Up Trend
        if current_fast > current_slow:
            return "BUY"

        # Strong Down Trend
        if current_fast < current_slow:
            return "SELL"

        return "HOLD"