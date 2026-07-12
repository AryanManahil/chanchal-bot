import MetaTrader5 as mt5
from loguru import logger
from app.risk.risk_manager import RiskManager


class TradingService:

    def __init__(self):
        self.risk = RiskManager()

    def place_order(self, symbol, signal, lot, sl_pips=30, tp_pips=60):

        account = self.risk.get_account_info()
        if account is None:
            logger.error("No account info")
            return None

        tick = mt5.symbol_info_tick(symbol)
        if tick is None:
            logger.error("No tick data")
            return None

        point = mt5.symbol_info(symbol).point

        if signal == "BUY":
            price = tick.ask
            sl = price - (sl_pips * point)
            tp = price + (tp_pips * point)
            order_type = mt5.ORDER_TYPE_BUY

        elif signal == "SELL":
            price = tick.bid
            sl = price + (sl_pips * point)
            tp = price - (tp_pips * point)
            order_type = mt5.ORDER_TYPE_SELL

        else:
            logger.info("Invalid signal")
            return None

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": lot,
            "type": order_type,
            "price": price,
            "sl": sl,
            "tp": tp,
            "deviation": 20,
            "magic": 2026001,
            "comment": "saas-bot",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }

        result = mt5.order_send(request)

        if result.retcode == mt5.TRADE_RETCODE_DONE:
            logger.info(f"TRADE SUCCESS: {signal} {symbol}")
        else:
            logger.error(f"TRADE FAILED: {result.retcode}")

        return result._asdict()