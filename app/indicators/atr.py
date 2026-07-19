import pandas as pd


class ATRIndicator:

    PERIOD = 14

    # Minimum ATR as % of price
    MIN_VOLATILITY = 0.002  # 0.2%

    # ==========================================
    # CALCULATE ATR
    # ==========================================

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        period: int = PERIOD,
    ) -> pd.Series:

        high_low = df["high"] - df["low"]

        high_close = (
            df["high"] -
            df["close"].shift()
        ).abs()

        low_close = (
            df["low"] -
            df["close"].shift()
        ).abs()

        tr = pd.concat(
            [
                high_low,
                high_close,
                low_close,
            ],
            axis=1,
        ).max(axis=1)

        return tr.rolling(period).mean()

    # ==========================================
    # SIGNAL
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
    ) -> str:

        if len(df) < cls.PERIOD + 2:
            return "HOLD"

        atr = cls.calculate(df)

        current_atr = atr.iloc[-1]
        current_price = df["close"].iloc[-1]

        volatility = current_atr / current_price

        if volatility >= cls.MIN_VOLATILITY:
            return "TRADE"

        return "HOLD"