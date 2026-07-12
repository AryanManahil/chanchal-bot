import MetaTrader5 as mt5
import pandas as pd


class MarketData:

    def get_rates(self, symbol, timeframe, bars=200):

        rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, bars)

        if rates is None:
            return None

        df = pd.DataFrame(rates)
        df["time"] = pd.to_datetime(df["time"], unit="s")

        return df

    def get_tick(self, symbol):

        tick = mt5.symbol_info_tick(symbol)

        if tick is None:
            return None

        return {
            "bid": tick.bid,
            "ask": tick.ask
        }