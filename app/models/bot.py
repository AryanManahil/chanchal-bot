from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    String,
    Float,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class Bot(Base):

    __tablename__ = "bots"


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
    # =====================================================

    user_id = Column(
        Integer,
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )


    user = relationship(
        "User",
        back_populates="bots",
    )



    # =====================================================
    # BASIC
    # =====================================================

    name = Column(
        String(100),
        nullable=False,
        index=True,
    )


    description = Column(
        String(255),
        nullable=True,
    )



    # =====================================================
    # MARKET
    # =====================================================

    symbol = Column(
        String(20),
        nullable=False,
        index=True,
    )


    timeframe = Column(
        String(10),
        nullable=False,
        default="M15",
    )



    # =====================================================
    # STRATEGY
    # =====================================================

    indicators = Column(
        JSON,
        nullable=False,
        default=list,
    )


    confirmation_required = Column(
        Integer,
        nullable=False,
        default=2,
    )



    # =====================================================
    # ATR STRATEGY SETTINGS
    # =====================================================

    atr_enabled = Column(
        Boolean,
        nullable=False,
        default=True,
    )


    atr_period = Column(
        Integer,
        nullable=False,
        default=14,
    )


    atr_sl_multiplier = Column(
        Float,
        nullable=False,
        default=2.0,
    )


    atr_tp_multiplier = Column(
        Float,
        nullable=False,
        default=3.0,
    )


    atr_trailing_multiplier = Column(
        Float,
        nullable=False,
        default=2.0,
    )


    atr_break_even_multiplier = Column(
        Float,
        nullable=False,
        default=1.0,
    )



    # =====================================================
    # MT5
    # =====================================================

    magic_number = Column(
        Integer,
        nullable=False,
        unique=True,
        index=True,
    )



    # =====================================================
    # STATUS
    # =====================================================

    status = Column(
        String(20),
        nullable=False,
        default="STOPPED",
        index=True,
    )


    enabled = Column(
        Boolean,
        nullable=False,
        default=True,
    )



    # =====================================================
    # SCHEDULER
    # =====================================================

    interval_seconds = Column(
        Integer,
        nullable=False,
        default=60,
    )


    last_run = Column(
        DateTime(timezone=True),
        nullable=True,
    )


    next_run = Column(
        DateTime(timezone=True),
        nullable=True,
    )



    # =====================================================
    # STATISTICS
    # =====================================================

    total_trades = Column(
        Integer,
        nullable=False,
        default=0,
    )


    winning_trades = Column(
        Integer,
        nullable=False,
        default=0,
    )


    losing_trades = Column(
        Integer,
        nullable=False,
        default=0,
    )


    total_profit = Column(
        Float,
        nullable=False,
        default=0.0,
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