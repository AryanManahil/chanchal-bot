import pandas as pd
import ta


class ADXIndicator:

    PERIOD = 14
    TREND_THRESHOLD = 25

    # ==========================================
    # CALCULATE ADX
    # ==========================================

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        period: int = PERIOD,
    ) -> pd.Series:

        return ta.trend.adx(
            df["high"],
            df["low"],
            df["close"],
            window=period,
        )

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

        adx = cls.calculate(df)

        current_adx = adx.iloc[-1]

        # Weak trend
        if current_adx < cls.TREND_THRESHOLD:
            return "HOLD"

        # Strong trend:
        # determine direction using price movement
        if df["close"].iloc[-1] > df["close"].iloc[-2]:
            return "BUY"

        if df["close"].iloc[-1] < df["close"].iloc[-2]:
            return "SELL"

        return "HOLD"