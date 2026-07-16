from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class EquityPoint:
    trade: int
    balance: float
    pnl: float
    cumulative_pnl: float


class EquityCurve:

    @staticmethod
    def build(
        trades: List[dict],
        initial_balance: float,
    ) -> List[EquityPoint]:
        """
        Build equity curve from completed trades.

        Required trade fields:

        {
            "profit": float
        }

        Returns:
            List[EquityPoint]
        """

        balance = initial_balance
        cumulative = 0.0

        curve: List[EquityPoint] = []

        for index, trade in enumerate(trades, start=1):

            profit = float(
                trade.get("profit", 0)
            )

            cumulative += profit
            balance += profit

            curve.append(
                EquityPoint(
                    trade=index,
                    balance=round(balance, 2),
                    pnl=round(profit, 2),
                    cumulative_pnl=round(cumulative, 2),
                )
            )

        return curve

    @staticmethod
    def balances(
        trades: List[dict],
        initial_balance: float,
    ) -> List[float]:
        """
        Returns only balance values.

        Example:
        [1000, 1005, 998, 1014, ...]
        """

        curve = EquityCurve.build(
            trades,
            initial_balance,
        )

        return [
            point.balance
            for point in curve
        ]

    @staticmethod
    def cumulative_profit(
        trades: List[dict],
    ) -> List[float]:
        """
        Returns cumulative profit.

        Example:
        [5, 2, 18, 14, ...]
        """

        curve = EquityCurve.build(
            trades,
            initial_balance=0,
        )

        return [
            point.cumulative_pnl
            for point in curve
        ]