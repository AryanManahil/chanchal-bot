from loguru import logger
import pandas as pd

from app.indicators.indicator_factory import IndicatorFactory
from app.strategies.base import BaseStrategy


class SuperTrendStrategy(BaseStrategy):
    """
    SuperTrend Strategy

    BUY
        Trend changes
        RED -> GREEN

    SELL
        Trend changes
        GREEN -> RED

    Returns

        BUY
        SELL
        HOLD
    """

    def __init__(
        self,
        period: int = 10,
        multiplier: float = 3.0,
    ):
        self.period = period
        self.multiplier = multiplier

    def generate_signal(
        self,
        df: pd.DataFrame,
    ) -> str:

        if df is None:
            return "HOLD"

        if len(df) < self.period + 5:
            return "HOLD"

        data = IndicatorFactory.supertrend(
            df,
            period=self.period,
            multiplier=self.multiplier,
        )

        prev = data.iloc[-2]
        curr = data.iloc[-1]

        logger.debug(
            f"SuperTrend | "
            f"Direction={curr['supertrend_direction']} "
            f"Value={curr['supertrend']:.5f}"
        )

        bullish = (
            prev["supertrend_direction"] == -1
            and curr["supertrend_direction"] == 1
        )

        bearish = (
            prev["supertrend_direction"] == 1
            and curr["supertrend_direction"] == -1
        )

        if bullish:
            return "BUY"

        if bearish:
            return "SELL"

        return "HOLD"