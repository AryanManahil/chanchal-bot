from sqlalchemy.orm import Session
from loguru import logger

from app.models.bot import Bot

from app.repositories.bot_repository import bot_repository

from app.services.base_service import BaseService

from app.services.bot_manager import bot_manager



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


            # NEW STRATEGY ENGINE
            indicators=bot.indicators,

            confirmation_required=
                bot.confirmation_required,


            # runtime
            status="STOPPED",

            enabled=True,

        )


        return self.create(
            db,
            db_bot
        )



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
            user_id
        )



    # ==================================================
    # GET BOT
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
            bot_id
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
            user_id
        )


        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        values = bot.model_dump(
            exclude_unset=True
        )



        for key, value in values.items():

            setattr(
                db_bot,
                key,
                value
            )



        return self.update(
            db,
            db_bot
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
            user_id
        )


        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        if db_bot.status == "RUNNING":

            bot_manager.stop(
                bot_id
            )



        self.delete(
            db,
            db_bot
        )


        logger.info(
            f"Bot deleted {bot_id}"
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
            user_id
        )



        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        if not db_bot.enabled:

            raise ValueError(
                "Bot is disabled"
            )



        if db_bot.status == "RUNNING":

            return {
                "status": "already_running",
                "bot_id": bot_id
            }



        try:


            db_bot.status = "RUNNING"


            db.commit()

            db.refresh(
                db_bot
            )



            result = bot_manager.start(
                db_bot
            )



            logger.info(
                f"BOT STARTED {db_bot.symbol}"
            )



            return {

                "database": "RUNNING",

                "runtime": result

            }



        except Exception as e:


            db.rollback()


            db_bot.status="STOPPED"

            db.commit()



            logger.error(
                f"Bot start failed {e}"
            )


            raise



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
            user_id
        )



        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        bot_manager.stop(
            bot_id
        )



        db_bot.status="STOPPED"



        logger.info(
            f"BOT STOPPED {db_bot.symbol}"
        )



        return self.update(
            db,
            db_bot
        )



    # ==================================================
    # RESTART BOT
    # ==================================================

    def restart_bot(
        self,
        db: Session,
        bot_id:int,
        user_id:int,
    ):


        db_bot = self.get_bot(
            db,
            bot_id,
            user_id
        )



        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        bot_manager.restart(
            db_bot
        )



        db_bot.status="RUNNING"



        return self.update(
            db,
            db_bot
        )



    # ==================================================
    # ENABLE BOT
    # ==================================================

    def enable_bot(
        self,
        db: Session,
        bot_id:int,
        user_id:int,
    ):


        db_bot=self.get_bot(
            db,
            bot_id,
            user_id
        )


        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        db_bot.enabled=True



        return self.update(
            db,
            db_bot
        )



    # ==================================================
    # DISABLE BOT
    # ==================================================

    def disable_bot(
        self,
        db: Session,
        bot_id:int,
        user_id:int,
    ):


        db_bot=self.get_bot(
            db,
            bot_id,
            user_id
        )



        if not db_bot:

            raise ValueError(
                "Bot not found"
            )



        if db_bot.status=="RUNNING":


            bot_manager.stop(
                bot_id
            )


            db_bot.status="STOPPED"



        db_bot.enabled=False



        return self.update(
            db,
            db_bot
        )



bot_service = BotService()