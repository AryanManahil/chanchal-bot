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


class Signal(Base):
    __tablename__ = "signals"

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
        nullable=True,
        index=True,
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
        nullable=False,
    )

    strategy = Column(
        String(50),
        nullable=False,
    )

    # ==============================
    # SIGNAL
    # ==============================
    signal = Column(
        String(10),
        nullable=False,
    )  # BUY / SELL / HOLD

    confidence = Column(
        Float,
        default=0.0,
    )

    price = Column(
        Float,
        nullable=False,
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
    # EXECUTION
    # ==============================
    executed = Column(
        String(10),
        default="NO",
    )
    # YES / NO

    trade_id = Column(
        Integer,
        ForeignKey("trades.id"),
        nullable=True,
        index=True,
    )

    # ==============================
    # REASON
    # ==============================
    reason = Column(
        String(255),
        nullable=True,
    )

    # Example:
    # EMA Cross
    # RSI Oversold
    # Breakout
    # News Filter

    # ==============================
    # CREATED
    # ==============================
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )