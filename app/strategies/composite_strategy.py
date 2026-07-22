from loguru import logger

from app.indicators.adx import ADXIndicator
from app.indicators.atr import ATRIndicator
from app.indicators.indicator_factory import IndicatorFactory


class CompositeStrategy:
    """
    Weighted Composite Strategy

    Trend
        EMA             30
        SuperTrend      30

    Momentum
        MACD            20
        RSI             20

    Filters
        ADX
        ATR
        Support / Resistance
    """

    WEIGHTS = {
        "EMA": 30,
        "SUPERTREND": 30,
        "MACD": 20,
        "RSI": 20,
    }

    DEFAULT_CONFIDENCE = 70

    def __init__(
        self,
        indicators,
        confirmation_required=1,
        minimum_confidence=DEFAULT_CONFIDENCE,
    ):

        self.indicators = {
            x.upper()
            for x in indicators
        }

        self.confirmation_required = max(
            1,
            confirmation_required,
        )

        self.minimum_confidence = max(
            50,
            minimum_confidence,
        )

    # =====================================================
    # MAIN
    # =====================================================

    def generate_signal(
        self,
        df,
        timeframe="M15",
    ):

        buy_score = 0
        sell_score = 0

        buy_count = 0
        sell_count = 0

        details = {}

        # ----------------------------------
        # SCORE INDICATORS
        # ----------------------------------

        for indicator, weight in self.WEIGHTS.items():

            if indicator not in self.indicators:
                continue

            signal = self._signal(
                indicator=indicator,
                df=df,
                timeframe=timeframe,
            )

            details[indicator] = {
                "signal": signal,
                "weight": weight,
            }

            if signal == "BUY":
                buy_score += weight
                buy_count += 1

            elif signal == "SELL":
                sell_score += weight
                sell_count += 1

        # ----------------------------------
        # CONFIRMATION FILTER
        # ----------------------------------

        if (
            buy_count < self.confirmation_required
            and
            sell_count < self.confirmation_required
        ):

            return self._result(
                signal="HOLD",
                buy=buy_score,
                sell=sell_score,
                details=details,
                reason="Confirmation failed",
            )

        # ----------------------------------
        # ADX FILTER
        # ----------------------------------

        if "ADX" in self.indicators:

            adx = ADXIndicator.analyze(
                df=df,
                timeframe=timeframe,
            )

            details["ADX"] = adx

            if not adx["allowed"]:

                return self._result(
                    "HOLD",
                    buy_score,
                    sell_score,
                    details,
                    adx["reason"],
                )

        # ----------------------------------
        # ATR FILTER
        # ----------------------------------

        if "ATR" in self.indicators:

            atr = ATRIndicator.analyze(
                df=df,
                timeframe=timeframe,
            )

            details["ATR"] = atr

            if not atr["allowed"]:

                return self._result(
                    "HOLD",
                    buy_score,
                    sell_score,
                    details,
                    atr["reason"],
                )

        # ----------------------------------
        # SUPPORT / RESISTANCE
        # ----------------------------------

        if "SUPPORT_RESISTANCE" in self.indicators:

            sr = IndicatorFactory.signal(
                "SUPPORT_RESISTANCE",
                df,
            )

            details["SUPPORT_RESISTANCE"] = sr

        # ----------------------------------
        # NO SCORE
        # ----------------------------------

        if buy_score == 0 and sell_score == 0:

            return self._result(
                "HOLD",
                buy_score,
                sell_score,
                details,
                "No score",
            )

        confidence = self._confidence(
            buy_score,
            sell_score,
        )

        if confidence < self.minimum_confidence:

            return self._result(
                "HOLD",
                buy_score,
                sell_score,
                details,
                "Low confidence",
            )

        if buy_score == sell_score:

            return self._result(
                "HOLD",
                buy_score,
                sell_score,
                details,
                "Equal score",
            )

        signal = (
            "BUY"
            if buy_score > sell_score
            else "SELL"
        )

        logger.info(
            f"""
=========================================
BUY SCORE      : {buy_score}

SELL SCORE     : {sell_score}

BUY SIGNALS    : {buy_count}

SELL SIGNALS   : {sell_count}

CONFIDENCE     : {confidence:.2f}%

SIGNAL         : {signal}
=========================================
"""
        )

        return self._result(
            signal,
            buy_score,
            sell_score,
            details,
            None,
        )

    # =====================================================
    # CONFIDENCE
    # =====================================================

    @staticmethod
    def _confidence(
        buy,
        sell,
    ):

        total = buy + sell

        if total == 0:
            return 0.0

        return round(
            max(buy, sell) / total * 100,
            2,
        )

    # =====================================================
    # RESULT
    # =====================================================

    def _result(
        self,
        signal,
        buy,
        sell,
        details,
        reason,
    ):

        return {

            "signal": signal,

            "buy_score": buy,

            "sell_score": sell,

            "confidence": self._confidence(
                buy,
                sell,
            ),

            "details": details,

            "reason": reason,

        }

    # =====================================================
    # INDICATOR SIGNAL
    # =====================================================

    def _signal(
        self,
        indicator,
        df,
        timeframe,
    ):

        try:

            return IndicatorFactory.signal(
                indicator,
                df,
                timeframe=timeframe,
            )

        except Exception as ex:

            logger.exception(
                f"{indicator}: {ex}"
            )

            return "HOLD"