import MetaTrader5 as mt5
from loguru import logger

from app.mt5.market import MarketData


class TradingService:

    def __init__(self):
        self.market = MarketData()
        self.magic_number = 2026001

    # =====================================================
    # PUBLIC
    # =====================================================

    def place_order(
            self,
            symbol: str,
            signal: str,
            lot: float,
            stop_loss: float,
            take_profit: float,
    ):

        if not self._check_connection():
            return None

        signal = signal.upper()

        symbol, info, tick = self._prepare_symbol(symbol)

        if not info:
            return None

        order_type, price = self._prepare_price(signal, tick)

        if order_type is None:
            return None

        price, sl, tp = self._prepare_levels(
            info=info,
            order_type=order_type,
            price=price,
            stop_loss=stop_loss,
            take_profit=take_profit,
        )

        if price is None:
            return None

        lot = self._normalize_lot(info, lot)

        request = self._build_request(
            symbol=symbol,
            lot=lot,
            order_type=order_type,
            price=price,
            sl=sl,
            tp=tp,
        )

        return self._send_request(request)

    # =====================================================
    # CONNECTION
    # =====================================================

    def _check_connection(self) -> bool:

        if mt5.account_info() is None:
            logger.error(f"MT5 unavailable: {mt5.last_error()}")
            return False

        return True

    # =====================================================
    # SYMBOL
    # =====================================================

    def _prepare_symbol(self, symbol):
        original = symbol

        symbol = self.market._resolve_symbol(symbol)

        if original != symbol:
            logger.info(
                f"Resolved symbol: {original} -> {symbol}"
            )

        info = mt5.symbol_info(symbol)

        if info is None:
            logger.error(
                f"Symbol not found: {symbol}"
            )

            return None, None, None

        if not info.visible:

            if not mt5.symbol_select(symbol, True):
                logger.error(
                    f"Cannot enable symbol: {symbol}"
                )

                return None, None, None

            info = mt5.symbol_info(symbol)

        tick = mt5.symbol_info_tick(symbol)

        if tick is None:
            logger.error(
                f"Cannot get tick: {symbol}"
            )

            return None, None, None

        logger.info(
            f"""
        =================================
        SYMBOL

        Name        : {symbol}

        Digits      : {info.digits}

        Point       : {info.point}

        Min Lot     : {info.volume_min}

        Max Lot     : {info.volume_max}

        Step        : {info.volume_step}

        Stop Level  : {info.trade_stops_level}

        Bid         : {tick.bid}

        Ask         : {tick.ask}
        =================================
        """
        )

        return symbol, info, tick

    # =====================================================
    # PRICE
    # =====================================================

    def _prepare_price(
            self,
            signal,
            tick,
    ):

        if signal == "BUY":
            return (
                mt5.ORDER_TYPE_BUY,
                tick.ask,
            )

        if signal == "SELL":
            return (
                mt5.ORDER_TYPE_SELL,
                tick.bid,
            )

        logger.error(
            f"Invalid signal: {signal}"
        )

        return None, None

    # =====================================================
    # LEVELS
    # =====================================================

    def _prepare_levels(
            self,
            info,
            order_type,
            price,
            stop_loss,
            take_profit,
    ):

        digits = info.digits

        price = round(price, digits)
        sl = round(stop_loss, digits)
        tp = round(take_profit, digits)

        logger.info(
            f"""
        =================================
        ORDER LEVELS

        Price : {price}

        SL    : {sl}

        TP    : {tp}
        =================================
        """
        )

        if not self._validate_levels(
                info=info,
                order_type=order_type,
                price=price,
                sl=sl,
                tp=tp,
        ):
            return None, None, None

        return price, sl, tp

    # =====================================================
    # VALIDATE LEVELS
    # =====================================================

    def _validate_levels(
            self,
            info,
            order_type,
            price,
            sl,
            tp,
    ):

        minimum_distance = (
                info.trade_stops_level * info.point
        )

        if minimum_distance <= 0:
            return True

        logger.info(
            f"""
        =================================
        BROKER STOP VALIDATION

        Minimum Distance : {minimum_distance:.5f}

        Price            : {price}

        SL               : {sl}

        TP               : {tp}
        =================================
        """
        )

        if order_type == mt5.ORDER_TYPE_BUY:

            sl_distance = price - sl
            tp_distance = tp - price

            if sl_distance < minimum_distance:
                logger.error(
                    f"""
        BUY StopLoss too close

        Current : {sl_distance:.5f}

        Required: {minimum_distance:.5f}
        """
                )

                return False

            if tp_distance < minimum_distance:
                logger.error(
                    f"""
        BUY TakeProfit too close

        Current : {tp_distance:.5f}

        Required: {minimum_distance:.5f}
        """
                )

                return False

        else:

            sl_distance = sl - price
            tp_distance = price - tp

            if sl_distance < minimum_distance:
                logger.error(
                    f"""
        SELL StopLoss too close

        Current : {sl_distance:.5f}

        Required: {minimum_distance:.5f}
        """
                )

                return False

            if tp_distance < minimum_distance:
                logger.error(
                    f"""
        SELL TakeProfit too close

        Current : {tp_distance:.5f}

        Required: {minimum_distance:.5f}
        """
                )

                return False

        return True

    # =====================================================
    # LOT
    # =====================================================

    def _normalize_lot(
            self,
            info,
            lot,
    ):

        lot = max(
            info.volume_min,
            lot,
        )

        lot = min(
            info.volume_max,
            lot,
        )

        step = info.volume_step or 0.01

        lot = round(
            round(lot / step) * step,
            2,
        )

        logger.info(
            f"""
        =================================
        LOT

        Requested : {lot}

        Min       : {info.volume_min}

        Max       : {info.volume_max}

        Step      : {step}
        =================================
        """
        )

        return lot

    # =====================================================
    # REQUEST
    # =====================================================

    def _build_request(
            self,
            symbol,
            lot,
            order_type,
            price,
            sl,
            tp,
    ):

        request = {

            "action": mt5.TRADE_ACTION_DEAL,

            "symbol": symbol,

            "volume": lot,

            "type": order_type,

            "price": price,

            "sl": sl,

            "tp": tp,

            "deviation": 50,

            "magic": self.magic_number,

            "comment": "Chanchal Forex Bot",

            "type_time": mt5.ORDER_TIME_GTC,

            "type_filling": mt5.ORDER_FILLING_IOC,

        }

        logger.info(
            f"""
        =================================
        ORDER REQUEST

        Symbol : {symbol}

        Lot    : {lot}

        Price  : {price}

        SL     : {sl}

        TP     : {tp}
        =================================
        """
        )

        return request

    # =====================================================
    # SEND ORDER
    # =====================================================

    def _send_request(
            self,
            request,
    ):

        filling_modes = [

            mt5.ORDER_FILLING_IOC,

            mt5.ORDER_FILLING_FOK,

            mt5.ORDER_FILLING_RETURN,

        ]

        result = None

        for filling in filling_modes:

            request["type_filling"] = filling

            logger.info(
                f"Trying filling mode {filling}"
            )

            result = mt5.order_send(request)

            if result is None:
                logger.error(
                    mt5.last_error()
                )

                continue

            if result.retcode == mt5.TRADE_RETCODE_DONE:
                logger.success(
                    f"""
        =================================

        TRADE SUCCESS

        Ticket  : {result.order}

        Filling : {filling}

        =================================
        """
                )

                return result._asdict()

            logger.warning(
                f"""
        =================================

        TRADE FAILED

        Filling : {filling}

        Retcode : {result.retcode}

        Comment : {result.comment}

        =================================
        """
            )

            if result.retcode != 10030:
                break

        logger.error(
            "Broker rejected every filling mode."
        )

        if result:
            return result._asdict()

        return None
