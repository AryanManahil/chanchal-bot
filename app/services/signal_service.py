from sqlalchemy.orm import Session

from app.models.signal import Signal
from app.repositories.signal_repository import signal_repository
from app.services.base_service import BaseService
from app.strategies.ema_rsi import EMARsiStrategy


class SignalService(BaseService):

    def __init__(self):
        super().__init__(signal_repository)
        self.strategy = EMARsiStrategy()

    # ==================================================
    # CRUD
    # ==================================================

    def create_signal(
        self,
        db: Session,
        signal: Signal,
    ):
        return self.create(db, signal)

    def get_signal(
        self,
        db: Session,
        signal_id: int,
    ):
        return self.get(db, signal_id)

    def delete_signal(
        self,
        db: Session,
        signal: Signal,
    ):
        return self.delete(db, signal)

    # ==================================================
    # GENERATE SIGNAL
    # ==================================================

    def generate(
        self,
        bot_id: int,
        db: Session,
    ):
        """
        Placeholder.

        Later:
        - Load Bot
        - Load candles
        - Run EMA/RSI strategy
        - Save signal
        """

        return {
            "message": "Signal generation not implemented",
            "bot_id": bot_id,
        }

    # ==================================================
    # STRATEGY
    # ==================================================

    def generate_signal(
        self,
        df,
    ):
        return self.strategy.generate_signal(df)

    # ==================================================
    # SAVE SIGNAL
    # ==================================================

    def save_signal(
        self,
        db: Session,
        user_id: int,
        bot_id: int,
        symbol: str,
        signal: str,
        price: float,
    ):
        db_signal = Signal(
            user_id=user_id,
            bot_id=bot_id,
            symbol=symbol,
            signal=signal,
            price=price,
        )

        return self.create(
            db,
            db_signal,
        )

    # ==================================================
    # DUPLICATE
    # ==================================================

    def is_duplicate(
        self,
        db: Session,
        bot_id: int,
        signal: str,
    ):
        last = self.repository.latest(
            db,
            bot_id,
        )

        if last is None:
            return False

        return last.signal == signal

    # ==================================================
    # LATEST
    # ==================================================

    def get_latest(
        self,
        db: Session,
        bot_id: int,
    ):
        return self.repository.latest(
            db,
            bot_id,
        )

    # ==================================================
    # HISTORY
    # ==================================================

    def history(
        self,
        db: Session,
        bot_id: int,
        limit: int = 100,
    ):
        return self.repository.history(
            db,
            bot_id,
            limit,
        )

    # ==================================================
    # USER SIGNALS
    # ==================================================

    def list_by_user(
        self,
        db: Session,
        user_id: int,
    ):
        return self.repository.list_by_user(
            db,
            user_id,
        )


signal_service = SignalService()