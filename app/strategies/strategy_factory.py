from app.strategies.ema_cross import EMACrossStrategy
from app.strategies.ema_rsi import EMARsiStrategy


class StrategyFactory:
    """
    Strategy Factory

    Creates strategy instances based on the strategy name
    stored in the database.
    """

    _strategies = {
        "EMA_CROSS": EMACrossStrategy,
        "EMA_RSI": EMARsiStrategy,
        # Future strategies
        # "MACD": MACDStrategy,
        # "BOLLINGER": BollingerStrategy,
        # "SUPPORT_RESISTANCE": SupportResistanceStrategy,
        # "PBD": PBDStrategy,
        # "ICT": ICTStrategy,
    }

    def create(self, strategy_name: str):

        if not strategy_name:
            return None

        strategy_class = self._strategies.get(
            strategy_name.strip().upper()
        )

        if strategy_class is None:
            return None

        return strategy_class()

    def available_strategies(self):

        return list(self._strategies.keys())