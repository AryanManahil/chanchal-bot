from sqlalchemy.orm import Session
import MetaTrader5 as mt5

from app.models.trade import Trade
from app.repositories.trade_repository import trade_repository
from app.services.base_service import BaseService
from app.services.trading_service import TradingService


class TradeService(BaseService):

    def __init__(self):
        super().__init__(trade_repository)
        self.mt5 = TradingService()

    # ==================================================
    # LIST USER TRADES
    # ==================================================

    def list_trades(
        self,
        db: Session,
        user_id: int,
    ):
        return self.repository.history(
            db,
            user_id,
        )

    # ==================================================
    # GET USER TRADE
    # ==================================================

    def get_trade(
        self,
        db: Session,
        trade_id: int,
        user_id: int,
    ):
        trade = self.get(
            db,
            trade_id,
        )

        if trade is None:
            return None

        if trade.user_id != user_id:
            return None

        return trade

    # ==================================================
    # OPEN TRADE
    # ==================================================

    def open_trade(
        self,
        db: Session,
        user_id: int,
        bot_id: int,
        symbol: str,
        signal: str,
        lot: float,
        sl_pips: float,
        tp_pips: float,
    ):

        result = self.mt5.place_order(
            symbol=symbol,
            signal=signal,
            lot=lot,
            sl_pips=sl_pips,
            tp_pips=tp_pips,
        )

        if not result:
            return None

        tick = mt5.symbol_info_tick(symbol)

        trade = Trade(
            user_id=user_id,
            bot_id=bot_id,
            symbol=symbol,
            signal=signal,
            lot=lot,
            entry_price=tick.bid if signal == "SELL" else tick.ask,
            sl=result.get("sl"),
            tp=result.get("tp"),
            order_id=str(result.get("order")),
            status="OPEN",
            profit=0.0,
        )

        return self.create(
            db,
            trade,
        )

    # ==================================================
    # CLOSE TRADE
    # ==================================================

    def close_trade(
        self,
        db: Session,
        trade_id: int,
        user_id: int,
        payload,
    ):
        trade = self.get_trade(
            db,
            trade_id,
            user_id,
        )

        if trade is None:
            raise ValueError("Trade not found")

        trade.status = "CLOSED"
        trade.exit_price = payload.exit_price
        trade.profit = payload.profit

        return self.update(
            db,
            trade,
        )

    # ==================================================
    # OPEN POSITIONS
    # ==================================================

    def open_positions(
        self,
        symbol: str,
    ):
        return mt5.positions_get(
            symbol=symbol,
        )

    # ==================================================
    # TRADE HISTORY
    # ==================================================

    def history(
        self,
        db: Session,
        user_id: int,
    ):
        return self.repository.history(
            db,
            user_id,
        )

    # ==================================================
    # WIN RATE
    # ==================================================

    def win_rate(
        self,
        db: Session,
        user_id: int,
    ):

        trades = self.history(
            db,
            user_id,
        )

        if not trades:
            return 0.0

        wins = sum(
            1
            for trade in trades
            if trade.profit > 0
        )

        return round(
            (wins / len(trades)) * 100,
            2,
        )


trade_service = TradeService()