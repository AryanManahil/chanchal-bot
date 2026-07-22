import MetaTrader5 as mt5
from loguru import logger


class PositionManager:


    def __init__(
        self,
        magic_number: int = 2026001,
        trailing_multiplier: float = 2.0,
        break_even_ratio: float = 1.0,
    ):

        self.magic_number = magic_number

        self.trailing_multiplier = (
            trailing_multiplier
        )

        self.break_even_ratio = (
            break_even_ratio
        )



    # =====================================================
    # GET POSITIONS
    # =====================================================

    def get_positions(
        self,
        symbol=None,
    ):


        positions = mt5.positions_get(
            symbol=symbol
        )


        if not positions:

            return []



        return [

            p for p in positions

            if p.magic == self.magic_number

        ]



    # =====================================================
    # MAIN MANAGER
    # =====================================================

    def manage_positions(
        self,
        atr_map: dict,
    ):


        positions = self.get_positions()


        if not positions:

            return



        for position in positions:


            try:

                self.manage_position(
                    position,
                    atr_map,
                )


            except Exception:


                logger.exception(
                    f"""
Position manager failed

Ticket:
{position.ticket}
"""
                )



    # =====================================================
    # SINGLE POSITION
    # =====================================================

    def manage_position(
        self,
        position,
        atr_map,
    ):


        atr = atr_map.get(
            position.symbol
        )


        if not atr:

            return



        if position.type == mt5.POSITION_TYPE_BUY:


            self._manage_buy(
                position,
                atr,
            )


        else:


            self._manage_sell(
                position,
                atr,
            )



    # =====================================================
    # BUY
    # =====================================================

    def _manage_buy(
        self,
        position,
        atr,
    ):


        tick = mt5.symbol_info_tick(
            position.symbol
        )


        if not tick:

            return



        price = tick.bid



        # ATR trailing stop

        new_sl = (

            price

            -
            (
                atr *
                self.trailing_multiplier
            )

        )



        # move only forward

        if position.sl:

            if new_sl <= position.sl:

                return



        self.modify_position(

            position,

            round(
                new_sl,
                self._digits(position.symbol)
            ),

            position.tp,

        )



    # =====================================================
    # SELL
    # =====================================================

    def _manage_sell(
        self,
        position,
        atr,
    ):


        tick = mt5.symbol_info_tick(
            position.symbol
        )


        if not tick:

            return



        price = tick.ask



        new_sl = (

            price

            +
            (
                atr *
                self.trailing_multiplier
            )

        )



        if position.sl:


            if new_sl >= position.sl:

                return



        self.modify_position(

            position,

            round(
                new_sl,
                self._digits(position.symbol)
            ),

            position.tp,

        )



    # =====================================================
    # MODIFY SL TP
    # =====================================================

    def modify_position(
        self,
        position,
        sl,
        tp,
    ):


        request = {

            "action":
            mt5.TRADE_ACTION_SLTP,


            "position":
            position.ticket,


            "symbol":
            position.symbol,


            "sl":
            sl,


            "tp":
            tp,


            "magic":
            self.magic_number,

        }



        result = mt5.order_send(
            request
        )



        if not result:


            logger.error(
                mt5.last_error()
            )

            return None



        if result.retcode == mt5.TRADE_RETCODE_DONE:


            logger.success(

                f"""
POSITION UPDATED

Ticket:
{position.ticket}

Symbol:
{position.symbol}

SL:
{sl}

TP:
{tp}
"""

            )

            return result._asdict()



        logger.warning(

            f"""
POSITION UPDATE FAILED

Retcode:
{result.retcode}

Comment:
{result.comment}
"""

        )


        return result._asdict()



    # =====================================================
    # CLOSE POSITION
    # =====================================================

    def close_position(
        self,
        position,
    ):


        tick = mt5.symbol_info_tick(
            position.symbol
        )


        if not tick:

            return None



        if position.type == mt5.POSITION_TYPE_BUY:


            price = tick.bid

            order_type = mt5.ORDER_TYPE_SELL


        else:


            price = tick.ask

            order_type = mt5.ORDER_TYPE_BUY



        request = {


            "action":
            mt5.TRADE_ACTION_DEAL,


            "position":
            position.ticket,


            "symbol":
            position.symbol,


            "volume":
            position.volume,


            "type":
            order_type,


            "price":
            price,


            "magic":
            self.magic_number,


            "comment":
            "PositionManager Close",


            "type_time":
            mt5.ORDER_TIME_GTC,


            "type_filling":
            mt5.ORDER_FILLING_IOC,

        }



        result = mt5.order_send(
            request
        )


        return (

            result._asdict()

            if result

            else None

        )



    # =====================================================
    # SYMBOL DIGITS
    # =====================================================

    def _digits(
        self,
        symbol,
    ):


        info = mt5.symbol_info(
            symbol
        )


        return (
            info.digits
            if info
            else 2
        )



position_manager = PositionManager()