import MetaTrader5 as mt5
import pandas as pd

from app.strategies.ema_rsi import EMARsiStrategy


class Backtester:

    def __init__(
        self,
        symbol="EURUSD",
        timeframe=mt5.TIMEFRAME_M15,
        risk_per_trade=0.01,
        sl_pips=30,
        tp_pips=60
    ):
        self.symbol = symbol
        self.timeframe = timeframe

        self.strategy = EMARsiStrategy()

        self.risk_per_trade = risk_per_trade
        self.sl_pips = sl_pips
        self.tp_pips = tp_pips

    # -----------------------------
    # LOAD DATA
    # -----------------------------
    def load_data(self, bars=1000):

        rates = mt5.copy_rates_from_pos(
            self.symbol,
            self.timeframe,
            0,
            bars
        )

        df = pd.DataFrame(rates)
        df["time"] = pd.to_datetime(df["time"], unit="s")

        return df

    # -----------------------------
    # BACKTEST CORE
    # -----------------------------
    def run(self, bars=1000):

        df = self.load_data(bars)

        trades = []
        equity = 0
        max_equity = 0
        max_drawdown = 0

        position = None

        for i in range(60, len(df)):

            slice_df = df.iloc[:i]
            signal = self.strategy.generate_signal(slice_df)

            price = df.iloc[i]["close"]

            # -------------------------
            # OPEN POSITION
            # -------------------------
            if position is None:

                if signal in ["BUY", "SELL"]:

                    sl, tp = self.calculate_levels(signal, price)

                    position = {
                        "type": signal,
                        "entry": price,
                        "sl": sl,
                        "tp": tp
                    }

            # -------------------------
            # MANAGE POSITION
            # -------------------------
            else:
                high = df.iloc[i]["high"]
                low = df.iloc[i]["low"]

                result = self.check_exit(position, high, low)

                if result is not None:

                    pnl = result
                    trades.append(pnl)

                    equity += pnl

                    # drawdown tracking
                    if equity > max_equity:
                        max_equity = equity

                    drawdown = max_equity - equity
                    if drawdown > max_drawdown:
                        max_drawdown = drawdown

                    position = None

        return self.analyze(trades, equity, max_drawdown)

    # -----------------------------
    # SL / TP LOGIC
    # -----------------------------
    def calculate_levels(self, signal, price):

        pip = 0.0001  # for EURUSD

        if signal == "BUY":
            sl = price - self.sl_pips * pip
            tp = price + self.tp_pips * pip

        else:
            sl = price + self.sl_pips * pip
            tp = price - self.tp_pips * pip

        return sl, tp

    # -----------------------------
    # EXIT CHECK
    # -----------------------------
    def check_exit(self, position, high, low):

        if position["type"] == "BUY":

            if low <= position["sl"]:
                return -self.sl_pips

            if high >= position["tp"]:
                return self.tp_pips

        if position["type"] == "SELL":

            if high >= position["sl"]:
                return -self.sl_pips

            if low <= position["tp"]:
                return self.tp_pips

        return None

    # -----------------------------
    # ANALYSIS
    # -----------------------------
    def analyze(self, trades, equity, max_drawdown):

        if len(trades) == 0:
            return {
                "message": "No trades generated"
            }

        wins = [t for t in trades if t > 0]
        losses = [t for t in trades if t <= 0]

        return {
            "total_trades": len(trades),
            "wins": len(wins),
            "losses": len(losses),
            "win_rate": round(len(wins) / len(trades) * 100, 2),
            "net_profit_pips": sum(trades),
            "final_equity": equity,
            "max_drawdown": max_drawdown
        }