from loguru import logger
import pandas as pd

from app.indicators.ema import EMAIndicator
from app.indicators.rsi import RSIIndicator
from app.strategies.base import BaseStrategy


class EMARsiStrategy(BaseStrategy):
    """
    EMA Cross + RSI Confirmation

    BUY
        EMA Fast crosses above EMA Slow
        RSI >= buy_rsi

    SELL
        EMA Fast crosses below EMA Slow
        RSI <= sell_rsi

    Returns
        BUY
        SELL
        HOLD
    """

    def __init__(
        self,
        ema_fast: int = 20,
        ema_slow: int = 50,
        rsi_period: int = 14,
        buy_rsi: int = 55,
        sell_rsi: int = 45,
    ):
        self.ema_fast = ema_fast
        self.ema_slow = ema_slow
        self.rsi_period = rsi_period
        self.buy_rsi = buy_rsi
        self.sell_rsi = sell_rsi

    def generate_signal(
        self,
        df: pd.DataFrame,
    ) -> str:

        if df is None:
            return "HOLD"

        if len(df) < self.ema_slow + self.rsi_period + 2:
            return "HOLD"

        data = df.copy()

        # ==========================================
        # INDICATORS
        # ==========================================

        data["ema_fast"] = EMAIndicator.calculate(
            data["close"],
            self.ema_fast,
        )

        data["ema_slow"] = EMAIndicator.calculate(
            data["close"],
            self.ema_slow,
        )

        data["rsi"] = RSIIndicator.calculate(
            data["close"],
            self.rsi_period,
        )

        prev = data.iloc[-2]
        curr = data.iloc[-1]

        if pd.isna(curr["rsi"]):
            return "HOLD"

        logger.debug(
            f"EMA RSI | "
            f"Fast={curr['ema_fast']:.5f} "
            f"Slow={curr['ema_slow']:.5f} "
            f"RSI={curr['rsi']:.2f}"
        )

        # ==========================================
        # BUY
        # ==========================================

        bullish_cross = (
            prev["ema_fast"] <= prev["ema_slow"]
            and curr["ema_fast"] > curr["ema_slow"]
        )

        if bullish_cross and curr["rsi"] >= self.buy_rsi:
            return "BUY"

        # ==========================================
        # SELL
        # ==========================================

        bearish_cross = (
            prev["ema_fast"] >= prev["ema_slow"]
            and curr["ema_fast"] < curr["ema_slow"]
        )

        if bearish_cross and curr["rsi"] <= self.sell_rsi:
            return "SELL"

        return "HOLD"