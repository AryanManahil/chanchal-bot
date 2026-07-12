from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.models.signal import Signal


class SignalRepository:

    # ==================================================
    # CREATE
    # ==================================================

    def create(
        self,
        db: Session,
        signal: Signal,
    ) -> Signal:

        db.add(signal)
        db.commit()
        db.refresh(signal)

        return signal

    # ==================================================
    # GET BY ID
    # ==================================================

    def get_by_id(
        self,
        db: Session,
        signal_id: int,
    ):

        return (
            db.query(Signal)
            .filter(Signal.id == signal_id)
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
            db.query(Signal)
            .order_by(desc(Signal.created_at))
            .all()
        )

    # ==================================================
    # UPDATE
    # ==================================================

    def update(
        self,
        db: Session,
        signal: Signal,
    ):

        db.commit()
        db.refresh(signal)

        return signal

    # ==================================================
    # DELETE
    # ==================================================

    def delete(
        self,
        db: Session,
        signal: Signal,
    ):

        db.delete(signal)
        db.commit()

        return signal

    # ==================================================
    # LATEST SIGNAL
    # ==================================================

    def latest(
        self,
        db: Session,
        bot_id: int,
    ):

        return (
            db.query(Signal)
            .filter(Signal.bot_id == bot_id)
            .order_by(desc(Signal.created_at))
            .first()
        )

    # ==================================================
    # SIGNAL HISTORY
    # ==================================================

    def history(
        self,
        db: Session,
        bot_id: int,
        limit: int = 100,
    ):

        return (
            db.query(Signal)
            .filter(Signal.bot_id == bot_id)
            .order_by(desc(Signal.created_at))
            .limit(limit)
            .all()
        )

    # ==================================================
    # USER SIGNALS
    # ==================================================

    def list_by_user(
        self,
        db: Session,
        user_id: int,
    ):

        return (
            db.query(Signal)
            .filter(Signal.user_id == user_id)
            .order_by(desc(Signal.created_at))
            .all()
        )

    # ==================================================
    # UPDATE STATUS
    # ==================================================

    def update_status(
        self,
        db: Session,
        signal: Signal,
        status: str,
    ):

        signal.status = status

        db.commit()
        db.refresh(signal)

        return signal


signal_repository = SignalRepository()