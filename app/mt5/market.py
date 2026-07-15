import MetaTrader5 as mt5
import pandas as pd
from loguru import logger


class MarketData:

    SYMBOL_ALIASES = {
        "XAUUSD": "GOLD",
        "XAGUSD": "SILVER",
    }

    def _resolve_symbol(self, symbol: str) -> str:
        """
        Resolve broker-specific symbol names.
        """

        # Exact symbol exists
        if mt5.symbol_info(symbol):
            return symbol

        # Alias exists
        alias = self.SYMBOL_ALIASES.get(symbol)
        if alias and mt5.symbol_info(alias):
            logger.info(f"Using broker symbol {alias} instead of {symbol}")
            return alias

        # Partial search
        symbols = mt5.symbols_get()

        if symbols:
            target = symbol.replace("/", "").upper()

            for s in symbols:
                name = s.name.upper()

                if (
                    target in name
                    or "XAU" in target and "GOLD" in name
                    or "GOLD" in target and "XAU" in name
                ):
                    logger.info(
                        f"Resolved symbol {symbol} -> {s.name}"
                    )
                    return s.name

        return symbol

    def get_rates(
            self,
            symbol: str,
            timeframe: int,
            bars: int = 300,
    ) -> pd.DataFrame | None:

        if mt5.terminal_info() is None:
            logger.error("MT5 terminal not connected")
            return None

        symbol = self._resolve_symbol(symbol)

        info = mt5.symbol_info(symbol)

        if info is None:
            logger.error(f"Symbol not found: {symbol}")
            return None

        if not info.visible:
            if not mt5.symbol_select(symbol, True):
                logger.error(f"Cannot select symbol: {symbol}")
                return None

        rates = mt5.copy_rates_from_pos(
            symbol,
            timeframe,
            0,
            bars,
        )

        if rates is None:
            logger.error(
                f"copy_rates_from_pos failed: {mt5.last_error()}"
            )
            return None

        if len(rates) == 0:
            logger.warning(f"No candle data for {symbol}")
            return None

        df = pd.DataFrame(rates)
        df["time"] = pd.to_datetime(df["time"], unit="s")

        return df

    def get_tick(self, symbol):

        symbol = self._resolve_symbol(symbol)

        tick = mt5.symbol_info_tick(symbol)

        if tick is None:
            logger.error(
                f"Tick unavailable: {symbol} {mt5.last_error()}"
            )
            return None

        return {
            "symbol": symbol,
            "bid": tick.bid,
            "ask": tick.ask,
        }