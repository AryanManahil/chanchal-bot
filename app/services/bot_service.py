from sqlalchemy.orm import Session

from app.models.bot import Bot
from app.repositories.bot_repository import bot_repository
from app.services.base_service import BaseService


class BotService(BaseService):

    def __init__(self):
        super().__init__(bot_repository)

    # ==================================================
    # CREATE BOT
    # ==================================================

    def create_bot(
        self,
        db: Session,
        user_id: int,
        bot,
    ):
        db_bot = Bot(
            user_id=user_id,
            name=bot.name,
            symbol=bot.symbol,
            timeframe=bot.timeframe,
            strategy=bot.strategy,
            status="inactive",
            enabled=True,
        )

        return self.create(db, db_bot)

    # ==================================================
    # LIST USER BOTS
    # ==================================================

    def list_bots(
        self,
        db: Session,
        user_id: int,
    ):
        return self.repository.list_by_user(
            db,
            user_id,
        )

    # ==================================================
    # GET USER BOT
    # ==================================================

    def get_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        return self.repository.get_user_bot(
            db,
            user_id,
            bot_id,
        )

    # ==================================================
    # UPDATE BOT
    # ==================================================

    def update_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
        bot,
    ):
        db_bot = self.get_bot(
            db,
            bot_id,
            user_id,
        )

        if db_bot is None:
            raise ValueError("Bot not found")

        values = bot.model_dump(exclude_unset=True)

        for key, value in values.items():
            setattr(db_bot, key, value)

        return self.update(
            db,
            db_bot,
        )

    # ==================================================
    # DELETE BOT
    # ==================================================

    def delete_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        db_bot = self.get_bot(
            db,
            bot_id,
            user_id,
        )

        if db_bot is None:
            raise ValueError("Bot not found")

        self.delete(
            db,
            db_bot,
        )

        return {
            "message": "Bot deleted"
        }

    # ==================================================
    # START BOT
    # ==================================================

    def start_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        db_bot = self.get_bot(
            db,
            bot_id,
            user_id,
        )

        if db_bot is None:
            raise ValueError("Bot not found")

        if db_bot.status == "running":
            raise ValueError("Bot already running")

        db_bot.status = "running"

        return self.update(
            db,
            db_bot,
        )

    # ==================================================
    # STOP BOT
    # ==================================================

    def stop_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        db_bot = self.get_bot(
            db,
            bot_id,
            user_id,
        )

        if db_bot is None:
            raise ValueError("Bot not found")

        db_bot.status = "stopped"

        return self.update(
            db,
            db_bot,
        )

    # ==================================================
    # RESTART BOT
    # ==================================================

    def restart_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        self.stop_bot(
            db,
            bot_id,
            user_id,
        )

        return self.start_bot(
            db,
            bot_id,
            user_id,
        )

    # ==================================================
    # ENABLE BOT
    # ==================================================

    def enable_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        db_bot = self.get_bot(
            db,
            bot_id,
            user_id,
        )

        if db_bot is None:
            raise ValueError("Bot not found")

        db_bot.enabled = True

        return self.update(
            db,
            db_bot,
        )

    # ==================================================
    # DISABLE BOT
    # ==================================================

    def disable_bot(
        self,
        db: Session,
        bot_id: int,
        user_id: int,
    ):
        db_bot = self.get_bot(
            db,
            bot_id,
            user_id,
        )

        if db_bot is None:
            raise ValueError("Bot not found")

        db_bot.enabled = False

        return self.update(
            db,
            db_bot,
        )


bot_service = BotService()