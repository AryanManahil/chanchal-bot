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
    def create(cls, name: str):

        if not name:
            raise ValueError("Indicator name is required.")

        indicator = cls._registry.get(name.upper())

        if indicator is None:
            raise ValueError(
                f"Indicator '{name}' not found. "
                f"Available: {', '.join(cls.available())}"
            )

        return indicator

    @classmethod
    def signal(cls, name: str, df, timeframe=None):

        indicator = cls.create(name)

        if not hasattr(indicator, "signal"):
            raise AttributeError(
                f"{indicator.__name__} does not implement signal()."
            )

        if name.upper() in {"ADX", "ATR"}:
            return indicator.signal(
                df,
                timeframe=timeframe,
            )

        return indicator.signal(df)
    # ==================================================
    # CALCULATE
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
    # RAW VALUE
    # ==================================================

    @classmethod
    def value(
        cls,
        name: str,
        df,
        *args,
        **kwargs,
    ):
        """
        Returns raw indicator output.

        Examples
        --------
        EMA -> pd.Series
        RSI -> pd.Series
        ADX -> pd.Series
        ATR -> pd.Series
        MACD -> (macd, signal, histogram)
        SUPPORT_RESISTANCE -> (support, resistance)
        """

        return cls.calculate(
            name,
            df,
            *args,
            **kwargs,
        )

    # ==================================================
    # AVAILABLE
    # ==================================================

    @classmethod
    def available(cls):

        return tuple(sorted(cls._registry.keys()))