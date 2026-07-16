from loguru import logger
import pandas as pd

from app.strategies.base import BaseStrategy
from app.indicators.indicator_factory import IndicatorFactory


class MACDStrategy(BaseStrategy):
    """
    MACD Strategy

    BUY
        MACD crosses ABOVE Signal

    SELL
        MACD crosses BELOW Signal

    Returns
    -------
    BUY
    SELL
    HOLD
    """

    def __init__(
        self,
        fast_period: int = 12,
        slow_period: int = 26,
        signal_period: int = 9,
    ):
        self.macd = IndicatorFactory.create(
            "macd",
            fast_period=fast_period,
            slow_period=slow_period,
            signal_period=signal_period,
        )

    # ==========================================================
    # SIGNAL
    # ==========================================================

    def generate_signal(
        self,
        df: pd.DataFrame,
    ) -> str:

        if df is None or df.empty:
            return "HOLD"

        data = self.macd.calculate(df)

        if len(data) < 2:
            return "HOLD"

        prev = data.iloc[-2]
        curr = data.iloc[-1]

        if (
            pd.isna(curr["macd"])
            or pd.isna(curr["signal"])
        ):
            return "HOLD"

        logger.debug(
            f"MACD | "
            f"MACD={curr['macd']:.5f} "
            f"Signal={curr['signal']:.5f} "
            f"Hist={curr['histogram']:.5f}"
        )

        bullish_cross = (
            prev["macd"] <= prev["signal"]
            and curr["macd"] > curr["signal"]
        )

        bearish_cross = (
            prev["macd"] >= prev["signal"]
            and curr["macd"] < curr["signal"]
        )

        if bullish_cross:
            return "BUY"

        if bearish_cross:
            return "SELL"

        return "HOLD"