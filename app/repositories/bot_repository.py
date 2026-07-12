from sqlalchemy.orm import Session

from app.models.bot import Bot


class BotRepository:

    # ==================================================
    # CREATE
    # ==================================================

    def create(
        self,
        db: Session,
        bot: Bot,
    ) -> Bot:

        db.add(bot)
        db.commit()
        db.refresh(bot)

        return bot

    # ==================================================
    # GET BY ID
    # ==================================================

    def get_by_id(
        self,
        db: Session,
        bot_id: int,
    ):

        return (
            db.query(Bot)
            .filter(Bot.id == bot_id)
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
            db.query(Bot)
            .order_by(Bot.id.desc())
            .all()
        )

    # ==================================================
    # USER BOT
    # ==================================================

    def get_user_bot(
        self,
        db: Session,
        user_id: int,
        bot_id: int,
    ):

        return (
            db.query(Bot)
            .filter(
                Bot.id == bot_id,
                Bot.user_id == user_id,
            )
            .first()
        )

    # ==================================================
    # USER BOT LIST
    # ==================================================

    def list_by_user(
        self,
        db: Session,
        user_id: int,
    ):

        return (
            db.query(Bot)
            .filter(Bot.user_id == user_id)
            .all()
        )

    # ==================================================
    # ACTIVE BOTS
    # ==================================================

    def list_active(
        self,
        db: Session,
    ):

        return (
            db.query(Bot)
            .filter(
                Bot.enabled == True,
                Bot.status == "active",
            )
            .all()
        )

    # ==================================================
    # UPDATE
    # ==================================================

    def update(
        self,
        db: Session,
        bot: Bot,
    ):

        db.commit()
        db.refresh(bot)

        return bot

    # ==================================================
    # DELETE
    # ==================================================

    def delete(
        self,
        db: Session,
        bot: Bot,
    ):

        db.delete(bot)
        db.commit()

        return bot


bot_repository = BotRepository()