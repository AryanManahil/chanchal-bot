from app.indicators.ema import EMAIndicator
from app.indicators.rsi import RSIIndicator
from app.indicators.macd import MACDIndicator
from app.indicators.atr import ATRIndicator
from app.indicators.adx import ADXIndicator
from app.indicators.supertrend import SuperTrendIndicator
from app.indicators.support_resistance import SupportResistanceIndicator


class IndicatorFactory:

    _registry = {
        "EMA": EMAIndicator,
        "RSI": RSIIndicator,
        "MACD": MACDIndicator,
        "ATR": ATRIndicator,
        "ADX": ADXIndicator,
        "SUPERTREND": SuperTrendIndicator,
        "SUPPORT_RESISTANCE": SupportResistanceIndicator,
    }

    # ==================================================
    # GET INDICATOR CLASS
    # ==================================================

    @classmethod
    def create(
        cls,
        name: str,
    ):

        if not name:
            raise ValueError("Indicator name is required.")

        indicator = cls._registry.get(
            name.upper()
        )

        if indicator is None:
            raise ValueError(
                f"Indicator '{name}' not found."
            )

        return indicator

    # ==================================================
    # GENERATE SIGNAL
    # ==================================================

    @classmethod
    def signal(
        cls,
        name: str,
        df,
    ):

        indicator = cls.create(name)

        if not hasattr(indicator, "signal"):
            raise AttributeError(
                f"{indicator.__name__} does not implement signal()."
            )

        return indicator.signal(df)

    # ==================================================
    # CALCULATE RAW INDICATOR
    # ==================================================

    @classmethod
    def calculate(
        cls,
        name: str,
        df,
        *args,
        **kwargs,
    ):

        indicator = cls.create(name)

        if not hasattr(indicator, "calculate"):
            raise AttributeError(
                f"{indicator.__name__} does not implement calculate()."
            )

        return indicator.calculate(
            df,
            *args,
            **kwargs,
        )

    # ==================================================
    # AVAILABLE INDICATORS
    # ==================================================

    @classmethod
    def available(cls):

        return sorted(
            cls._registry.keys()
        )