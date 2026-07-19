from loguru import logger

from app.indicators.indicator_factory import IndicatorFactory


class CompositeStrategy:

    def __init__(
        self,
        indicators: list[str],
        confirmation_required: int = 1,
    ):

        self.indicators = [
            indicator.upper()
            for indicator in indicators
        ]

        self.confirmation_required = max(
            1,
            confirmation_required,
        )

    # ==================================================
    # GENERATE SIGNAL
    # ==================================================

    def generate_signal(
        self,
        df,
    ):

        votes = []

        for indicator in self.indicators:

            signal = self._run_indicator(
                indicator,
                df,
            )

            if signal in ("BUY", "SELL"):
                votes.append(signal)

        logger.debug(
            f"Indicator votes: {votes}"
        )

        buy_votes = votes.count("BUY")
        sell_votes = votes.count("SELL")

        if buy_votes >= self.confirmation_required:
            return "BUY"

        if sell_votes >= self.confirmation_required:
            return "SELL"

        return "HOLD"

    # ==================================================
    # RUN SINGLE INDICATOR
    # ==================================================

    def _run_indicator(
        self,
        indicator: str,
        df,
    ):

        try:

            return IndicatorFactory.signal(
                indicator,
                df,
            )

        except Exception as ex:

            logger.exception(
                f"{indicator} failed: {ex}"
            )

            return None