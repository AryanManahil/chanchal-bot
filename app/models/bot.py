from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func

from app.db.database import Base


class Bot(Base):
    __tablename__ = "bots"

    # ===================================
    # PRIMARY KEY
    # ===================================
    id = Column(Integer, primary_key=True, index=True)

    # ===================================
    # OWNER
    # ===================================
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    # ===================================
    # BASIC INFO
    # ===================================
    name = Column(
        String(100),
        nullable=False,
    )

    description = Column(
        String(255),
        nullable=True,
    )

    # ===================================
    # MARKET
    # ===================================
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

    # ===================================
    # STRATEGY
    # ===================================
    strategy = Column(
        String(50),
        default="EMA_RSI",
    )

    # ===================================
    # MT5
    # ===================================
    magic_number = Column(
        Integer,
        unique=True,
        index=True,
    )

    # ===================================
    # BOT STATUS
    # ===================================
    status = Column(
        String(20),
        default="STOPPED",
    )
    # RUNNING
    # STOPPED
    # PAUSED
    # ERROR

    enabled = Column(
        Boolean,
        default=True,
    )

    # ===================================
    # SCHEDULER
    # ===================================
    interval_seconds = Column(
        Integer,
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

    # ===================================
    # STATISTICS
    # ===================================
    total_trades = Column(
        Integer,
        default=0,
    )

    winning_trades = Column(
        Integer,
        default=0,
    )

    losing_trades = Column(
        Integer,
        default=0,
    )

    total_profit = Column(
        String(50),
        default="0.00",
    )

    # ===================================
    # AUDIT
    # ===================================
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )