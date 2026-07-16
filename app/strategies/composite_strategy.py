from loguru import logger

from app.indicators.indicator_factory import IndicatorFactory



class CompositeStrategy:


    def __init__(
        self,
        indicators:list[str],
        confirmation_required:int=1,
    ):

        self.indicators = [
            x.upper()
            for x in indicators
        ]

        self.confirmation_required = (
            confirmation_required
        )



    # =====================================
    # SIGNAL GENERATOR
    # =====================================

    def generate_signal(
        self,
        df
    ):


        votes = []


        for indicator in self.indicators:


            signal = (
                self._run_indicator(
                    indicator,
                    df
                )
            )


            if signal:

                votes.append(signal)



        logger.debug(
            f"Indicator votes {votes}"
        )



        buy_count = votes.count(
            "BUY"
        )

        sell_count = votes.count(
            "SELL"
        )



        if buy_count >= self.confirmation_required:

            return "BUY"



        if sell_count >= self.confirmation_required:

            return "SELL"



        return "HOLD"





    # =====================================
    # INDICATOR ROUTER
    # =====================================

    def _run_indicator(
        self,
        indicator,
        df
    ):



        if indicator == "EMA":

            return (
                IndicatorFactory
                .ema_signal(df)
            )


        if indicator == "RSI":

            return (
                IndicatorFactory
                .rsi_signal(df)
            )



        if indicator == "MACD":

            return (
                IndicatorFactory
                .macd_signal(df)
            )



        if indicator == "SUPERTREND":

            return (
                IndicatorFactory
                .supertrend_signal(df)
            )



        if indicator == "ADX":

            return (
                IndicatorFactory
                .adx_signal(df)
            )


        if indicator == "ATR":

            return (
                IndicatorFactory
                .atr_signal(df)
            )


        return None