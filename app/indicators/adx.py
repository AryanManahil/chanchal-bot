import pandas as pd
import ta


class ADXIndicator:
    """
    Average Directional Index (ADX)

    Measures trend strength only.
    """

    PERIOD = 14

    THRESHOLDS = {
        "M5": 18,
        "M15": 20,
        "M30": 22,
        "H1": 25,
        "H4": 25,
        "D1": 30,
    }

    DEFAULT_THRESHOLD = 20

    # ==========================================
    # CALCULATE
    # ==========================================

    @classmethod
    def calculate(
        cls,
        df: pd.DataFrame,
        period: int | None = None,
    ) -> pd.Series:

        period = period or cls.PERIOD

        return ta.trend.adx(
            high=df["high"],
            low=df["low"],
            close=df["close"],
            window=period,
        )

    # ==========================================
    # CURRENT VALUE
    # ==========================================

    @classmethod
    def current(
        cls,
        df: pd.DataFrame,
    ) -> float:

        return float(
            cls.calculate(df).iloc[-1]
        )

    # ==========================================
    # THRESHOLD
    # ==========================================

    @classmethod
    def threshold(
        cls,
        timeframe: str = "M15",
    ) -> float:

        return cls.THRESHOLDS.get(
            timeframe.upper(),
            cls.DEFAULT_THRESHOLD,
        )

    # ==========================================
    # ANALYZE
    # ==========================================

    @classmethod
    def analyze(
        cls,
        df: pd.DataFrame,
        timeframe: str = "M15",
    ) -> dict:

        if len(df) < cls.PERIOD:

            return {
                "allowed": False,
                "adx": 0.0,
                "threshold": cls.threshold(timeframe),
                "reason": "Not enough candles",
            }

        value = cls.current(df)

        limit = cls.threshold(timeframe)

        return {
            "allowed": value >= limit,
            "adx": round(value, 2),
            "threshold": limit,
            "reason": (
                "Strong trend"
                if value >= limit
                else "Weak trend"
            ),
        }

    # ==========================================
    # BACKWARD COMPATIBILITY
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
        timeframe: str = "M15",
    ) -> str:

        return (
            "TREND"
            if cls.analyze(
                df,
                timeframe,
            )["allowed"]
            else "HOLD"
        )