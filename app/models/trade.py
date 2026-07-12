from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func

from app.db.database import Base


class Trade(Base):
    __tablename__ = "trades"

    # ==============================
    # PRIMARY KEY
    # ==============================
    id = Column(Integer, primary_key=True, index=True)

    # ==============================
    # SAAS RELATIONSHIPS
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
        nullable=True,
        index=True,
    )

    signal_id = Column(
        Integer,
        ForeignKey("signals.id"),
        nullable=True,
        index=True,
    )

    # ==============================
    # MT5 INFORMATION
    # ==============================
    ticket = Column(
        String(50),
        unique=True,
        nullable=True,
        index=True,
    )

    order_id = Column(
        String(50),
        nullable=True,
        index=True,
    )

    magic_number = Column(
        Integer,
        default=2026001,
    )

    # ==============================
    # MARKET
    # ==============================
    symbol = Column(
        String(20),
        nullable=False,
        index=True,
    )

    timeframe = Column(
        String(10),
        nullable=True,
    )

    side = Column(
        String(10),
        nullable=False,
    )  # BUY / SELL

    # ==============================
    # POSITION
    # ==============================
    lot = Column(
        Float,
        nullable=False,
    )

    open_price = Column(
        Float,
        nullable=False,
    )

    close_price = Column(
        Float,
        nullable=True,
    )

    stop_loss = Column(
        Float,
        nullable=True,
    )

    take_profit = Column(
        Float,
        nullable=True,
    )

    # ==============================
    # RESULT
    # ==============================
    profit = Column(
        Float,
        default=0.0,
    )

    swap = Column(
        Float,
        default=0.0,
    )

    commission = Column(
        Float,
        default=0.0,
    )

    # ==============================
    # STATUS
    # ==============================
    status = Column(
        String(20),
        default="OPEN",
    )
    # OPEN
    # CLOSED
    # CANCELLED
    # FAILED

    close_reason = Column(
        String(50),
        nullable=True,
    )
    # TP
    # SL
    # MANUAL
    # SIGNAL
    # ERROR

    # ==============================
    # TIMESTAMPS
    # ==============================
    opened_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    closed_at = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )