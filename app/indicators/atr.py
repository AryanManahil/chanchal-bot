import pandas as pd
import ta


class ATRIndicator:
    """
    Average True Range (ATR)

    Used as a volatility filter.
    """

    PERIOD = 14

    # Relative ATR thresholds (ATR / Price)
    MIN_VOLATILITY = {
        "M5": 0.0010,
        "M15": 0.0012,
        "M30": 0.0015,
        "H1": 0.0018,
        "H4": 0.0022,
        "D1": 0.0025,
    }

    DEFAULT_THRESHOLD = 0.0012

    # =====================================================
    # CALCULATE ATR
    # =====================================================

    @classmethod
    def calculate(
        cls,
        df: pd.DataFrame,
        period: int | None = None,
    ) -> pd.Series:

        period = period or cls.PERIOD

        return ta.volatility.average_true_range(
            high=df["high"],
            low=df["low"],
            close=df["close"],
            window=period,
        )

    # =====================================================
    # CURRENT ATR
    # =====================================================

    @classmethod
    def current(
        cls,
        df: pd.DataFrame,
    ) -> float:

        return float(
            cls.calculate(df).iloc[-1]
        )

    # =====================================================
    # VOLATILITY
    # =====================================================

    @classmethod
    def volatility(
        cls,
        df: pd.DataFrame,
    ) -> float:

        atr = cls.current(df)

        price = float(df["close"].iloc[-1])

        return atr / price

    # =====================================================
    # TRADE FILTER
    # =====================================================

    @classmethod
    def is_tradeable(
        cls,
        df: pd.DataFrame,
        timeframe: str = "M15",
    ) -> dict:

        if len(df) < cls.PERIOD:

            return {
                "allowed": False,
                "reason": "Not enough candles",
                "atr": 0.0,
                "volatility": 0.0,
                "threshold": cls.DEFAULT_THRESHOLD,
            }

        atr = cls.current(df)

        price = float(df["close"].iloc[-1])

        volatility = atr / price

        threshold = cls.MIN_VOLATILITY.get(
            timeframe.upper(),
            cls.DEFAULT_THRESHOLD,
        )

        allowed = volatility >= threshold

        return {
            "allowed": allowed,
            "reason": (
                "OK"
                if allowed
                else "Low volatility"
            ),
            "atr": round(atr, 2),
            "price": round(price, 2),
            "volatility": round(volatility, 5),
            "threshold": threshold,
        }