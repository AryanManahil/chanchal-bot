import ta


class ADXIndicator:

    @staticmethod
    def calculate(df, period=14):

        return ta.trend.adx(
            df["high"],
            df["low"],
            df["close"],
            window=period,
        )