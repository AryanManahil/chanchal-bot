from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)

from sqlalchemy.orm import relationship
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
    # One Risk profile per user
    # =====================================================

    user_id = Column(
        Integer,
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        unique=True,
        index=True,
    )


    user = relationship(
        "User",
        back_populates="risk",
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
    # MONEY MANAGEMENT
    # =====================================================

    # FIXED / DYNAMIC

    risk_mode = Column(
        String(20),
        nullable=False,
        default="DYNAMIC",
    )


    # Percentage of balance per trade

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
    # TRADE LIMITS
    # =====================================================

    max_open_positions = Column(
        Integer,
        nullable=False,
        default=1,
    )


    max_trades_per_day = Column(
        Integer,
        nullable=False,
        default=5,
    )


    cooldown_seconds = Column(
        Integer,
        nullable=False,
        default=300,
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



    # =====================================================
    # TRADE DIRECTION FILTER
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


    # =====================================================
    # MARKET FILTERS
    # =====================================================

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
    # EMERGENCY PROTECTION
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
        nullable=False,
        server_default=func.now(),
    )


    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )