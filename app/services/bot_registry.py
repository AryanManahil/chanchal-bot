from app.db.database import SessionLocal
from app.models.bot import Bot


class BotRegistry:

    def get_active_bots(self):
        db = SessionLocal()
        try:
            return db.query(Bot).filter(Bot.status == "active").all()
        finally:
            db.close()


bot_registry = BotRegistry()