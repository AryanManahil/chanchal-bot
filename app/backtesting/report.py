from __future__ import annotations

from typing import Any

from app.backtest.metrics import BacktestMetrics
from app.backtest.equity_curve import EquityCurve


class BacktestReport:

    @staticmethod
    def generate(
        trades: list[dict],
        initial_balance: float,
    ) -> dict[str, Any]:
        """
        Generate complete backtest report.

        Parameters
        ----------
        trades : list
            Completed trades

        initial_balance : float

        Returns
        -------
        dict
        """

        metrics = BacktestMetrics.calculate(
            trades
        )

        equity = EquityCurve.build(
            trades,
            initial_balance,
        )

        final_balance = (
            equity[-1].balance
            if equity
            else initial_balance
        )

        total_profit = (
            final_balance
            - initial_balance
        )

        total_return = (
            (
                total_profit
                / initial_balance
            )
            * 100
            if initial_balance > 0
            else 0
        )

        return {

            "summary": {

                "initial_balance": round(
                    initial_balance,
                    2,
                ),

                "final_balance": round(
                    final_balance,
                    2,
                ),

                "net_profit": round(
                    total_profit,
                    2,
                ),

                "return_percent": round(
                    total_return,
                    2,
                ),
            },

            "metrics": metrics,

            "equity_curve": [
                {
                    "trade": p.trade,
                    "balance": p.balance,
                    "profit": p.pnl,
                    "cumulative_profit": p.cumulative_pnl,
                }
                for p in equity
            ],

            "trades": trades,
        }

    @staticmethod
    def print(
        report: dict,
    ) -> None:

        summary = report["summary"]
        metrics = report["metrics"]

        print("\n")
        print("=" * 60)
        print("BACKTEST REPORT")
        print("=" * 60)

        print(
            f"Initial Balance : {summary['initial_balance']}"
        )

        print(
            f"Final Balance   : {summary['final_balance']}"
        )

        print(
            f"Net Profit      : {summary['net_profit']}"
        )

        print(
            f"Return %        : {summary['return_percent']}"
        )

        print("-" * 60)

        print(
            f"Total Trades    : {metrics['total_trades']}"
        )

        print(
            f"Wins            : {metrics['wins']}"
        )

        print(
            f"Losses          : {metrics['losses']}"
        )

        print(
            f"Win Rate        : {metrics['win_rate']}%"
        )

        print(
            f"Profit Factor   : {metrics['profit_factor']}"
        )

        print(
            f"Expectancy      : {metrics['expectancy']}"
        )

        print(
            f"Average Win     : {metrics['average_win']}"
        )

        print(
            f"Average Loss    : {metrics['average_loss']}"
        )

        print(
            f"Max Drawdown    : {metrics['max_drawdown']}%"
        )

        print("=" * 60)