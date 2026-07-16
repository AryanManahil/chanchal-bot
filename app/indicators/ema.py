import pandas as pd


class EMAIndicator:

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        period: int
    ) -> pd.Series:

        return (
            df["close"]
            .ewm(
                span=period,
                adjust=False
            )
            .mean()
        )