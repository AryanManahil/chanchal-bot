import pandas as pd


class MACDIndicator:

    FAST = 12
    SLOW = 26
    SIGNAL = 9

    # ==========================================
    # CALCULATE MACD
    # ==========================================

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        fast: int = FAST,
        slow: int = SLOW,
        signal: int = SIGNAL,
    ):

        ema_fast = (
            df["close"]
            .ewm(span=fast, adjust=False)
            .mean()
        )

        ema_slow = (
            df["close"]
            .ewm(span=slow, adjust=False)
            .mean()
        )

        macd = ema_fast - ema_slow

        signal_line = (
            macd
            .ewm(span=signal, adjust=False)
            .mean()
        )

        histogram = macd - signal_line

        return macd, signal_line, histogram

    # ==========================================
    # SIGNAL
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
    ) -> str:

        if len(df) < cls.SLOW + cls.SIGNAL:
            return "HOLD"

        macd, signal_line, _ = cls.calculate(df)

        prev_macd = macd.iloc[-2]
        curr_macd = macd.iloc[-1]

        prev_signal = signal_line.iloc[-2]
        curr_signal = signal_line.iloc[-1]

        # Bullish crossover
        if prev_macd <= prev_signal and curr_macd > curr_signal:
            return "BUY"

        # Bearish crossover
        if prev_macd >= prev_signal and curr_macd < curr_signal:
            return "SELL"

        return "HOLD"