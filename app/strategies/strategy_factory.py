from app.strategies.composite_strategy import CompositeStrategy


class StrategyFactory:


    # =====================================
    # CREATE STRATEGY FROM INDICATORS
    # =====================================

    @classmethod
    def create(
        cls,
        indicators:list[str],
        confirmation_required:int = 1,
    ):


        if not indicators:

            return None



        return CompositeStrategy(

            indicators=indicators,

            confirmation_required=
                confirmation_required

        )



    # =====================================
    # AVAILABLE INDICATORS
    # =====================================

    @classmethod
    def available(cls):

        return [

            "EMA",

            "RSI",

            "MACD",

            "ATR",

            "ADX",

            "SUPERTREND",

            "SUPPORT_RESISTANCE"

        ]