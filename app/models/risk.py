from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.sql import func

from app.db.database import Base


class Risk(Base):
    __tablename__ = "risk"

    # =====================================================
    # PRIMARY KEY
    # =====================================================

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # =====================================================
    # OWNER
    # One default profile per user
    # =====================================================

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        unique=True,
        index=True,
    )

    # =====================================================
    # GLOBAL
    # =====================================================

    enabled = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    # =====================================================
    # POSITION SIZE
    # =====================================================

    # DYNAMIC | FIXED
    risk_mode = Column(
        String(20),
        nullable=False,
        default="DYNAMIC",
    )

    risk_percent = Column(
        Float,
        nullable=False,
        default=1.0,
    )

    fixed_lot = Column(
        Float,
        nullable=True,
    )

    min_lot = Column(
        Float,
        nullable=False,
        default=0.01,
    )

    max_lot = Column(
        Float,
        nullable=False,
        default=5.0,
    )

    # =====================================================
    # TRADE PROTECTION
    # =====================================================

    stop_loss_pips = Column(
        Float,
        nullable=False,
        default=30,
    )

    take_profit_pips = Column(
        Float,
        nullable=False,
        default=60,
    )

    risk_reward_ratio = Column(
        Float,
        nullable=False,
        default=2.0,
    )

    trailing_stop = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    trailing_stop_pips = Column(
        Float,
        nullable=False,
        default=15,
    )

    break_even = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    break_even_pips = Column(
        Float,
        nullable=False,
        default=10,
    )

    # =====================================================
    # ACCOUNT PROTECTION
    # =====================================================

    max_daily_loss_percent = Column(
        Float,
        nullable=False,
        default=3.0,
    )

    max_daily_profit_percent = Column(
        Float,
        nullable=False,
        default=10.0,
    )

    max_drawdown_percent = Column(
        Float,
        nullable=False,
        default=15.0,
    )

    max_trades_per_day = Column(
        Integer,
        nullable=False,
        default=5,
    )

    max_open_positions = Column(
        Integer,
        nullable=False,
        default=1,
    )

    cooldown_seconds = Column(
        Integer,
        nullable=False,
        default=300,
    )

    # =====================================================
    # TRADE FILTERS
    # =====================================================

    allow_buy = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    allow_sell = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    allow_news_trading = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    trading_session = Column(
        String(20),
        nullable=False,
        default="ALL",
    )

    # =====================================================
    # EMERGENCY SETTINGS
    # =====================================================

    close_all_on_daily_loss = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    disable_bot_on_daily_loss = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    close_all_on_disconnect = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    # =====================================================
    # AUDIT
    # =====================================================

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )