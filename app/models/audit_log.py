from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)

    # 🔗 SaaS tracking
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=True)
    bot_instance_id = Column(Integer, nullable=True)

    # 📌 Event info
    event_type = Column(String(50), nullable=False)
    message = Column(String(255), nullable=False)

    # 📊 optional metadata (BUY/SELL, risk, etc.)
    symbol = Column(String(20), nullable=True)
    signal = Column(String(10), nullable=True)

    # ⏱ timestamp
    created_at = Column(DateTime(timezone=True), server_default=func.now())