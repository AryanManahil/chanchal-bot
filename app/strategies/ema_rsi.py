from loguru import logger
import pandas as pd

from app.strategies.base import BaseStrategy


class EMARsiStrategy(BaseStrategy):
    """
    EMA Cross + RSI Confirmation

    BUY:
        EMA20 crosses above EMA50
        RSI >= 55

    SELL:
        EMA20 crosses below EMA50
        RSI <= 45

    Returns:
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

    # ==========================================
    # RSI
    # ==========================================

    def calculate_rsi(
        self,
        df: pd.DataFrame,
    ) -> pd.Series:

        delta = df["close"].diff()

        gain = delta.where(delta > 0, 0)

        loss = -delta.where(delta < 0, 0)

        avg_gain = gain.rolling(
            self.rsi_period
        ).mean()

        avg_loss = loss.rolling(
            self.rsi_period
        ).mean()

        rs = avg_gain / avg_loss.replace(
            0,
            0.000001,
        )

        return 100 - (
            100 / (1 + rs)
        )

    # ==========================================
    # SIGNAL
    # ==========================================

    def generate_signal(
        self,
        df: pd.DataFrame,
    ) -> str:

        if df is None:
            return "HOLD"

        if len(df) < self.ema_slow + self.rsi_period:
            return "HOLD"

        data = df.copy()

        data["ema_fast"] = (
            data["close"]
            .ewm(
                span=self.ema_fast,
                adjust=False,
            )
            .mean()
        )

        data["ema_slow"] = (
            data["close"]
            .ewm(
                span=self.ema_slow,
                adjust=False,
            )
            .mean()
        )

        data["rsi"] = self.calculate_rsi(data)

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

        bullish_cross = (
            prev["ema_fast"] <= prev["ema_slow"]
            and curr["ema_fast"] > curr["ema_slow"]
        )

        bearish_cross = (
            prev["ema_fast"] >= prev["ema_slow"]
            and curr["ema_fast"] < curr["ema_slow"]
        )

        if (
            bullish_cross
            and curr["rsi"] >= self.buy_rsi
        ):
            return "BUY"

        if (
            bearish_cross
            and curr["rsi"] <= self.sell_rsi
        ):
            return "SELL"

        return "HOLD"