from loguru import logger
import pandas as pd

from app.indicators.ema import EMAIndicator
from app.strategies.base import BaseStrategy


class EMACrossStrategy(BaseStrategy):
    """
    Fast EMA Cross Strategy

    BUY
        EMA Fast crosses above EMA Slow

    SELL
        EMA Fast crosses below EMA Slow

    Otherwise
        HOLD
    """

    def __init__(
        self,
        fast_period: int = 20,
        slow_period: int = 50,
    ):

        self.fast_period = fast_period
        self.slow_period = slow_period

    def generate_signal(
        self,
        df: pd.DataFrame,
    ) -> str:

        if df is None:
            return "HOLD"

        if len(df) < self.slow_period + 2:
            return "HOLD"

        data = df.copy()

        data["ema_fast"] = EMAIndicator.calculate(
            data["close"],
            self.fast_period,
        )

        data["ema_slow"] = EMAIndicator.calculate(
            data["close"],
            self.slow_period,
        )

        prev = data.iloc[-2]
        curr = data.iloc[-1]

        logger.debug(
            f"EMA Cross | "
            f"Fast={curr['ema_fast']:.5f} "
            f"Slow={curr['ema_slow']:.5f}"
        )

        bullish_cross = (
            prev["ema_fast"] <= prev["ema_slow"]
            and curr["ema_fast"] > curr["ema_slow"]
        )

        bearish_cross = (
            prev["ema_fast"] >= prev["ema_slow"]
            and curr["ema_fast"] < curr["ema_slow"]
        )

        if bullish_cross:
            return "BUY"

        if bearish_cross:
            return "SELL"

        return "HOLD"