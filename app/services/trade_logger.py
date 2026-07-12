from sqlalchemy.orm import Session

from app.models.trade import Trade


class TradeLogger:

    @staticmethod
    def save_trade(
        db: Session,
        symbol: str,
        signal: str,
        volume: float,
        entry_price: float,
        stop_loss: float,
        take_profit: float,
        ticket: str,
    ):

        trade = Trade(
            symbol=symbol,
            signal=signal,
            volume=volume,
            entry_price=entry_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            mt5_ticket=ticket,
        )

        db.add(trade)
        db.commit()
        db.refresh(trade)

        return trade