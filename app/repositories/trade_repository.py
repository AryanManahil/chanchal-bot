from datetime import datetime, timezone

from sqlalchemy import desc, func
from sqlalchemy.orm import Session

from app.models.trade import Trade


class TradeRepository:

    # ==================================================
    # CREATE
    # ==================================================

    def create(
        self,
        db: Session,
        trade: Trade,
    ) -> Trade:

        db.add(trade)
        db.commit()
        db.refresh(trade)

        return trade

    # ==================================================
    # GET BY ID
    # ==================================================

    def get_by_id(
        self,
        db: Session,
        trade_id: int,
    ):

        return (
            db.query(Trade)
            .filter(Trade.id == trade_id)
            .first()
        )

    # ==================================================
    # GET ALL
    # ==================================================

    def get_all(
        self,
        db: Session,
    ):

        return (
            db.query(Trade)
            .order_by(desc(Trade.created_at))
            .all()
        )

    # ==================================================
    # UPDATE
    # ==================================================

    def update(
        self,
        db: Session,
        trade: Trade,
    ):

        db.commit()
        db.refresh(trade)

        return trade

    # ==================================================
    # DELETE
    # ==================================================

    def delete(
        self,
        db: Session,
        trade: Trade,
    ):

        db.delete(trade)
        db.commit()

    # ==================================================
    # OPEN POSITIONS
    # ==================================================

    def open_positions(
        self,
        db: Session,
        user_id: int,
        bot_id: int,
    ):

        return (
            db.query(Trade)
            .filter(
                Trade.user_id == user_id,
                Trade.bot_id == bot_id,
                Trade.status == "OPEN",
            )
            .all()
        )

    # ==================================================
    # OPEN POSITION COUNT
    # ==================================================

    def open_position_count(
        self,
        db: Session,
        user_id: int,
        bot_id: int,
    ):

        return (
            db.query(Trade)
            .filter(
                Trade.user_id == user_id,
                Trade.bot_id == bot_id,
                Trade.status == "OPEN",
            )
            .count()
        )

    # ==================================================
    # HISTORY
    # ==================================================

    def history(
        self,
        db: Session,
        user_id: int,
        limit: int = 100,
    ):

        return (
            db.query(Trade)
            .filter(Trade.user_id == user_id)
            .order_by(desc(Trade.created_at))
            .limit(limit)
            .all()
        )

    # ==================================================
    # TODAY TRADE COUNT
    # ==================================================

    def today_trade_count(
        self,
        db: Session,
        user_id: int,
        bot_id: int,
    ):

        today = datetime.now(timezone.utc).date()

        return (
            db.query(Trade)
            .filter(
                Trade.user_id == user_id,
                Trade.bot_id == bot_id,
                func.date(Trade.created_at) == today,
            )
            .count()
        )

    # ==================================================
    # TOTAL PROFIT
    # ==================================================

    def total_profit(
        self,
        db: Session,
        user_id: int,
    ):

        return (
            db.query(
                func.coalesce(
                    func.sum(Trade.profit),
                    0,
                )
            )
            .filter(Trade.user_id == user_id)
            .scalar()
        )

    # ==================================================
    # WIN COUNT
    # ==================================================

    def win_count(
        self,
        db: Session,
        user_id: int,
    ):

        return (
            db.query(Trade)
            .filter(
                Trade.user_id == user_id,
                Trade.profit > 0,
            )
            .count()
        )

    # ==================================================
    # LOSS COUNT
    # ==================================================

    def loss_count(
        self,
        db: Session,
        user_id: int,
    ):

        return (
            db.query(Trade)
            .filter(
                Trade.user_id == user_id,
                Trade.profit < 0,
            )
            .count()
        )


trade_repository = TradeRepository()