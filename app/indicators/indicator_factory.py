from app.indicators.ema import EMAIndicator
from app.indicators.rsi import RSIIndicator
from app.indicators.macd import MACDIndicator
from app.indicators.atr import ATRIndicator
from app.indicators.adx import ADXIndicator
from app.indicators.supertrend import SuperTrendIndicator


class IndicatorFactory:

    _registry = {
        "EMA": EMAIndicator,
        "RSI": RSIIndicator,
        "MACD": MACDIndicator,
        "ATR": ATRIndicator,
        "ADX": ADXIndicator,
        "SUPERTREND": SuperTrendIndicator,
    }

    # ==================================================
    # Generic Factory
    # ==================================================

    @classmethod
    def create(cls, name: str):

        indicator = cls._registry.get(name.upper())

        if indicator is None:
            raise ValueError(f"Indicator '{name}' not found.")

        return indicator

    # ==================================================
    # EMA
    # ==================================================

    @classmethod
    def ema(
        cls,
        df,
        period=20,
    ):
        return cls.create("EMA").calculate(
            df,
            period,
        )

    # ==================================================
    # RSI
    # ==================================================

    @classmethod
    def rsi(
        cls,
        df,
        period=14,
    ):
        return cls.create("RSI").calculate(
            df,
            period,
        )

    # ==================================================
    # MACD
    # ==================================================

    @classmethod
    def macd(
        cls,
        df,
        fast_period=12,
        slow_period=26,
        signal_period=9,
    ):
        return cls.create("MACD").calculate(
            df,
            fast_period,
            slow_period,
            signal_period,
        )

    # ==================================================
    # ATR
    # ==================================================

    @classmethod
    def atr(
        cls,
        df,
        period=14,
    ):
        return cls.create("ATR").calculate(
            df,
            period,
        )

    # ==================================================
    # ADX
    # ==================================================

    @classmethod
    def adx(
        cls,
        df,
        period=14,
    ):
        return cls.create("ADX").calculate(
            df,
            period,
        )

    # ==================================================
    # SUPERTREND
    # ==================================================

    @classmethod
    def supertrend(
        cls,
        df,
        period=10,
        multiplier=3.0,
    ):
        return cls.create("SUPERTREND").calculate(
            df,
            period,
            multiplier,
        )