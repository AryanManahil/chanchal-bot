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

        prev_fast = fast.iloc[-2]
        prev_slow = slow.iloc[-2]

        curr_fast = fast.iloc[-1]
        curr_slow = slow.iloc[-1]

        # Bullish crossover
        if (
            prev_fast <= prev_slow
            and curr_fast > curr_slow
        ):
            return "BUY"

        # Bearish crossover
        if (
            prev_fast >= prev_slow
            and curr_fast < curr_slow
        ):
            return "SELL"

        return "HOLD"