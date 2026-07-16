from dataclasses import asdict

import pandas as pd


class BacktestMetrics:

    @staticmethod
    def calculate(trades):

        if not trades:

            return {
                "total_trades": 0,
                "wins": 0,
                "losses": 0,
                "win_rate": 0.0,
                "net_profit": 0.0,
                "gross_profit": 0.0,
                "gross_loss": 0.0,
                "profit_factor": 0.0,
                "average_profit": 0.0,
                "average_win": 0.0,
                "average_loss": 0.0,
                "largest_win": 0.0,
                "largest_loss": 0.0,
                "expectancy": 0.0,
                "average_trade_bars": 0.0,
            }

        # ---------------------------------------
        # Convert Trade objects -> DataFrame
        # ---------------------------------------

        df = pd.DataFrame(
            [
                asdict(t)
                for t in trades
            ]
        )

        profits = df["profit"]

        wins = profits[profits > 0]

        losses = profits[profits < 0]

        total_trades = len(df)

        total_wins = len(wins)

        total_losses = len(losses)

        gross_profit = wins.sum()

        gross_loss = abs(losses.sum())

        net_profit = profits.sum()

        win_rate = (
            total_wins / total_trades * 100
        )

        if gross_loss == 0:

            profit_factor = float("inf")

        else:

            profit_factor = (
                gross_profit /
                gross_loss
            )

        average_profit = profits.mean()

        average_win = (
            wins.mean()
            if total_wins
            else 0
        )

        average_loss = (
            losses.mean()
            if total_losses
            else 0
        )

        largest_win = (
            wins.max()
            if total_wins
            else 0
        )

        largest_loss = (
            losses.min()
            if total_losses
            else 0
        )

        expectancy = average_profit

        average_trade_bars = (
            df["bars"].mean()
        )

        return {

            "total_trades":
                int(total_trades),

            "wins":
                int(total_wins),

            "losses":
                int(total_losses),

            "win_rate":
                round(win_rate, 2),

            "net_profit":
                round(net_profit, 2),

            "gross_profit":
                round(gross_profit, 2),

            "gross_loss":
                round(gross_loss, 2),

            "profit_factor":
                round(profit_factor, 2)
                if profit_factor != float("inf")
                else "Infinity",

            "average_profit":
                round(average_profit, 2),

            "average_win":
                round(average_win, 2),

            "average_loss":
                round(average_loss, 2),

            "largest_win":
                round(largest_win, 2),

            "largest_loss":
                round(largest_loss, 2),

            "expectancy":
                round(expectancy, 2),

            "average_trade_bars":
                round(average_trade_bars, 2),

        }