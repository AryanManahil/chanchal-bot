import MetaTrader5 as mt5
from loguru import logger

from app.mt5.market import MarketData
from app.risk.risk_manager import RiskManager


class TradingService:

    def __init__(self):

        self.risk = RiskManager()
        self.market = MarketData()
        self.magic_number = 2026001


    # =====================================================
    # PLACE ORDER
    # =====================================================

    def place_order(
        self,
        symbol: str,
        signal: str,
        lot: float,
        sl_pips: float = 30,
        tp_pips: float = 60,
    ):


        # -------------------------------
        # MT5 CONNECTION
        # -------------------------------

        if mt5.account_info() is None:

            logger.error(
                f"MT5 unavailable {mt5.last_error()}"
            )

            return None



        # -------------------------------
        # SYMBOL MAP
        # -------------------------------

        original = symbol

        symbol = self.market._resolve_symbol(
            symbol
        )


        if original != symbol:

            logger.info(
                f"{original} -> {symbol}"
            )



        info = mt5.symbol_info(symbol)


        if info is None:

            logger.error(
                f"Symbol missing {symbol}"
            )

            return None



        if not info.visible:

            if not mt5.symbol_select(
                symbol,
                True
            ):

                logger.error(
                    "Cannot enable symbol"
                )

                return None



        tick = mt5.symbol_info_tick(
            symbol
        )


        if tick is None:

            logger.error(
                "No tick"
            )

            return None



        # -------------------------------
        # PRICE
        # -------------------------------

        digits = info.digits
        point = info.point


        if signal.upper()=="BUY":

            order_type = mt5.ORDER_TYPE_BUY
            price = tick.ask


        elif signal.upper()=="SELL":

            order_type = mt5.ORDER_TYPE_SELL
            price = tick.bid


        else:

            return None



        # -------------------------------
        # SMART STOP DISTANCE
        # -------------------------------


        # Broker minimum
        stops = info.trade_stops_level * point


        # Safety distance
        minimum_distance = max(
            stops,
            point * 100
        )


        logger.info(
            f"""
STOP CHECK

Symbol: {symbol}

Point:
{point}

Broker stop:
{stops}

Final distance:
{minimum_distance}
"""
        )



        # -------------------------------
        # CREATE SL TP
        # -------------------------------

        # =============================================
        # SL / TP DISTANCE
        # =============================================

        # Gold uses 0.01 as one point.
        # Forex 5-digit brokers: 1 pip = point * 10
        if symbol.upper() in ("XAUUSD", "GOLD"):
            pip_value = 0.01
        else:
            pip_value = point * 10

        sl_distance = max(
            sl_pips * pip_value,
            minimum_distance,
        )

        tp_distance = max(
            tp_pips * pip_value,
            minimum_distance,
        )

        # =============================================
        # SL / TP
        # =============================================

        if order_type == mt5.ORDER_TYPE_BUY:

            sl = price - sl_distance
            tp = price + tp_distance

        else:

            sl = price + sl_distance
            tp = price - tp_distance

        # =============================================
        # ROUND
        # =============================================

        price = round(price, digits)
        sl = round(sl, digits)
        tp = round(tp, digits)


        # -------------------------------
        # LOT
        # -------------------------------


        lot = max(
            info.volume_min,
            lot
        )


        lot = min(
            info.volume_max,
            lot
        )


        lot = round(
            lot,
            2
        )



        # -------------------------------
        # FILLING MODE
        # -------------------------------


        filling_modes = [
            mt5.ORDER_FILLING_IOC,
            mt5.ORDER_FILLING_FOK,
            mt5.ORDER_FILLING_RETURN,
        ]


        filling = None


        for mode in filling_modes:

            request_test = {

                "action":
                    mt5.TRADE_ACTION_DEAL,

                "symbol":
                    symbol,

                "volume":
                    lot,

                "type":
                    order_type,

                "price":
                    price,

                "sl":
                    sl,

                "tp":
                    tp,

                "deviation":
                    50,

                "magic":
                    self.magic_number,

                "comment":
                    "Chanchal Forex Bot",

                "type_time":
                    mt5.ORDER_TIME_GTC,

                "type_filling":
                    mode,
            }


            check = mt5.order_check(
                request_test
            )


            if check and check.retcode == 0:

                filling = mode
                break



        if filling is None:

            logger.error(
                "No supported filling mode"
            )

            filling = mt5.ORDER_FILLING_RETURN




        # -------------------------------
        # FINAL REQUEST
        # -------------------------------


        request = {


            "action":
                mt5.TRADE_ACTION_DEAL,


            "symbol":
                symbol,


            "volume":
                lot,


            "type":
                order_type,


            "price":
                price,


            "sl":
                sl,


            "tp":
                tp,


            "deviation":
                50,


            "magic":
                self.magic_number,


            "comment":
                "Chanchal Forex Bot",


            "type_time":
                mt5.ORDER_TIME_GTC,


            "type_filling":
                filling,

        }



        logger.info(
            request
        )



        # -------------------------------
        # SEND
        # -------------------------------


        result = mt5.order_send(
            request
        )


        if result is None:

            logger.error(
                mt5.last_error()
            )

            return None



        data = result._asdict()



        if result.retcode == mt5.TRADE_RETCODE_DONE:


            logger.success(
                f"""
TRADE SUCCESS

Symbol:
{symbol}

Side:
{signal}

Lot:
{lot}

Ticket:

"""
            )


        else:


            logger.error(
                f"""
TRADE FAILED

Code:
{result.retcode}

Message:
{result.comment}

"""
            )


        return data