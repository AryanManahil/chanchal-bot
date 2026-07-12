
from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Boolean,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func

from app.db.database import Base


class Risk(Base):
    __tablename__ = "risk"

    # ==============================
    # PRIMARY KEY
    # ==============================
    id = Column(Integer, primary_key=True, index=True)

    # ==============================
    # SAAS RELATIONSHIP
    # ==============================
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    bot_id = Column(
        Integer,
        ForeignKey("bots.id"),
        nullable=False,
        index=True,
    )

    # ==============================
    # POSITION SIZE
    # ==============================
    risk_percent = Column(
        Float,
        default=1.0,
    )

    fixed_lot = Column(
        Float,
        nullable=True,
    )

    use_fixed_lot = Column(
        Boolean,
        default=False,
    )

    # ==============================
    # STOP LOSS / TAKE PROFIT
    # ==============================
    stop_loss_pips = Column(
        Float,
        default=30,
    )

    take_profit_pips = Column(
        Float,
        default=60,
    )

    trailing_stop = Column(
        Boolean,
        default=False,
    )

    trailing_stop_pips = Column(
        Float,
        default=15,
    )

    break_even = Column(
        Boolean,
        default=False,
    )

    break_even_pips = Column(
        Float,
        default=10,
    )

    # ==============================
    # DAILY LIMITS
    # ==============================
    max_daily_loss_percent = Column(
        Float,
        default=3.0,
    )

    max_daily_profit_percent = Column(
        Float,
        default=10.0,
    )

    max_trades_per_day = Column(
        Integer,
        default=3,
    )

    max_open_positions = Column(
        Integer,
        default=1,
    )

    # ==============================
    # FILTERS
    # ==============================
    allow_buy = Column(
        Boolean,
        default=True,
    )

    allow_sell = Column(
        Boolean,
        default=True,
    )

    allow_news_trading = Column(
        Boolean,
        default=False,
    )

    enabled = Column(
        Boolean,
        default=True,
    )

    # ==============================
    # AUDIT
    # ==============================
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )