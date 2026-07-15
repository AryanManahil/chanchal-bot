from abc import ABC, abstractmethod

import pandas as pd


class BaseStrategy(ABC):
    """
    Base class for all trading strategies.
    """

    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"

    def __init__(self, min_candles: int = 100):
        self.min_candles = min_candles

    # =====================================================
    # PUBLIC
    # =====================================================

    @abstractmethod
    def generate_signal(
        self,
        df: pd.DataFrame,
    ) -> str:
        """
        Returns one of:

            BUY
            SELL
            HOLD
        """
        raise NotImplementedError

    # =====================================================
    # HELPERS
    # =====================================================

    def validate_data(
        self,
        df: pd.DataFrame,
    ) -> bool:

        if df is None:
            return False

        if df.empty:
            return False

        if len(df) < self.min_candles:
            return False

        required = {
            "open",
            "high",
            "low",
            "close",
        }

        return required.issubset(df.columns)

    def hold(self) -> str:
        return self.HOLD

    def buy(self) -> str:
        return self.BUY

    def sell(self) -> str:
        return self.SELL