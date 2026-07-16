from __future__ import annotations

from itertools import product
from typing import Any

import pandas as pd

from app.backtest.engine import BacktestEngine


class StrategyOptimizer:
    """
    Generic Strategy Optimizer

    Example
    -------
    optimizer = StrategyOptimizer(df)

    best = optimizer.optimize(
        strategy_class=EMACrossStrategy,
        param_grid={
            "fast_period": [10, 20, 30],
            "slow_period": [50, 100],
        }
    )
    """

    def __init__(
        self,
        data: pd.DataFrame,
        initial_balance: float = 1000.0,
    ):
        self.data = data
        self.initial_balance = initial_balance

    # =====================================================
    # PARAMETER COMBINATIONS
    # =====================================================

    @staticmethod
    def _parameter_sets(
        grid: dict[str, list[Any]]
    ):
        keys = list(grid.keys())

        values = list(grid.values())

        for combo in product(*values):
            yield dict(zip(keys, combo))

    # =====================================================
    # OPTIMIZE
    # =====================================================

    def optimize(
        self,
        strategy_class,
        param_grid: dict[str, list[Any]],
    ):

        best_result = None

        best_metric = float("-inf")

        results = []

        for params in self._parameter_sets(param_grid):

            strategy = strategy_class(**params)

            engine = BacktestEngine(
                strategy=strategy,
                initial_balance=self.initial_balance,
            )

            report = engine.run(self.data)

            metrics = report["metrics"]

            score = metrics["net_profit"]

            row = {
                **params,
                **metrics,
            }

            results.append(row)

            if score > best_metric:

                best_metric = score

                best_result = row

        return {
            "best": best_result,
            "results": results,
        }

    # =====================================================
    # TOP N
    # =====================================================

    def top_results(
        self,
        strategy_class,
        param_grid,
        top_n: int = 10,
    ):

        result = self.optimize(
            strategy_class,
            param_grid,
        )

        rows = sorted(
            result["results"],
            key=lambda x: x["net_profit"],
            reverse=True,
        )

        return rows[:top_n]