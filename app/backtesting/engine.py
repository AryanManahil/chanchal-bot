from dataclasses import dataclass

import pandas as pd


@dataclass
class Trade:

    side: str

    entry_price: float

    exit_price: float

    entry_time: object

    exit_time: object

    profit: float

    bars: int


class BacktestEngine:

    def __init__(
        self,
        strategy,
        initial_balance=10000,
        lot=1.0,
    ):

        self.strategy = strategy

        self.initial_balance = initial_balance

        self.balance = initial_balance

        self.lot = lot

        self.position = None

        self.entry_price = None

        self.entry_time = None

        self.entry_bar = None

        self.trades = []

        self.equity = []

    # =======================================================
    # RUN
    # =======================================================

    def run(self, df: pd.DataFrame):

        if df is None or len(df) < 100:
            return []

        for i in range(100, len(df)):

            history = df.iloc[: i + 1]

            signal = self.strategy.generate_signal(
                history
            )

            candle = history.iloc[-1]

            price = candle["close"]

            time = candle["time"]

            self._process_signal(
                signal,
                price,
                time,
                i,
            )

            self.equity.append(
                self.balance
            )

        if self.position is not None:

            self._close_trade(
                df.iloc[-1]["close"],
                df.iloc[-1]["time"],
                len(df),
            )

        return self.trades

    # =======================================================
    # SIGNAL
    # =======================================================

    def _process_signal(
        self,
        signal,
        price,
        time,
        bar,
    ):

        if signal == "HOLD":
            return

        if self.position is None:

            self.position = signal

            self.entry_price = price

            self.entry_time = time

            self.entry_bar = bar

            return

        if signal != self.position:

            self._close_trade(
                price,
                time,
                bar,
            )

            self.position = signal

            self.entry_price = price

            self.entry_time = time

            self.entry_bar = bar

    # =======================================================
    # CLOSE
    # =======================================================

    def _close_trade(
        self,
        price,
        time,
        bar,
    ):

        if self.position == "BUY":

            profit = (
                price -
                self.entry_price
            ) * self.lot

        else:

            profit = (
                self.entry_price -
                price
            ) * self.lot

        self.balance += profit

        self.trades.append(

            Trade(

                side=self.position,

                entry_price=self.entry_price,

                exit_price=price,

                entry_time=self.entry_time,

                exit_time=time,

                profit=profit,

                bars=bar - self.entry_bar,

            )

        )

        self.position = None

        self.entry_price = None

        self.entry_time = None

        self.entry_bar = None