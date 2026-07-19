import pandas as pd


class SuperTrendIndicator:

    PERIOD = 10
    MULTIPLIER = 3.0

    def __init__(
        self,
        period: int = PERIOD,
        multiplier: float = MULTIPLIER,
    ):
        self.period = period
        self.multiplier = multiplier

    # ==========================================
    # CALCULATE
    # ==========================================

    def calculate(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        data = df.copy()

        high = data["high"]
        low = data["low"]
        close = data["close"]

        tr1 = high - low
        tr2 = (high - close.shift()).abs()
        tr3 = (low - close.shift()).abs()

        tr = pd.concat(
            [tr1, tr2, tr3],
            axis=1,
        ).max(axis=1)

        atr = tr.rolling(
            self.period
        ).mean()

        hl2 = (high + low) / 2

        upperband = hl2 + self.multiplier * atr
        lowerband = hl2 - self.multiplier * atr

        final_upper = upperband.copy()
        final_lower = lowerband.copy()

        supertrend = pd.Series(index=data.index, dtype=float)
        direction = pd.Series(index=data.index, dtype=int)

        direction.iloc[0] = 1
        supertrend.iloc[0] = lowerband.iloc[0]

        for i in range(1, len(data)):

            if (
                upperband.iloc[i] < final_upper.iloc[i - 1]
                or close.iloc[i - 1] > final_upper.iloc[i - 1]
            ):
                final_upper.iloc[i] = upperband.iloc[i]
            else:
                final_upper.iloc[i] = final_upper.iloc[i - 1]

            if (
                lowerband.iloc[i] > final_lower.iloc[i - 1]
                or close.iloc[i - 1] < final_lower.iloc[i - 1]
            ):
                final_lower.iloc[i] = lowerband.iloc[i]
            else:
                final_lower.iloc[i] = final_lower.iloc[i - 1]

            if supertrend.iloc[i - 1] == final_upper.iloc[i - 1]:
                direction.iloc[i] = (
                    -1
                    if close.iloc[i] < final_upper.iloc[i]
                    else 1
                )
            else:
                direction.iloc[i] = (
                    1
                    if close.iloc[i] > final_lower.iloc[i]
                    else -1
                )

            if direction.iloc[i] == 1:
                supertrend.iloc[i] = final_lower.iloc[i]
            else:
                supertrend.iloc[i] = final_upper.iloc[i]

        data["atr"] = atr
        data["supertrend"] = supertrend
        data["supertrend_direction"] = direction

        return data

    # ==========================================
    # SIGNAL
    # ==========================================

    @classmethod
    def signal(
        cls,
        df: pd.DataFrame,
    ) -> str:

        if len(df) < cls.PERIOD + 5:
            return "HOLD"

        indicator = cls()

        data = indicator.calculate(df)

        prev = data["supertrend_direction"].iloc[-2]
        curr = data["supertrend_direction"].iloc[-1]

        # Trend changed from DOWN → UP
        if prev == -1 and curr == 1:
            return "BUY"

        # Trend changed from UP → DOWN
        if prev == 1 and curr == -1:
            return "SELL"

        return "HOLD"