from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(255), unique=True, index=True, nullable=False)

    password_hash = Column(String(255), nullable=False)

    plan = Column(String(20), default="free")

    status = Column(String(20), default="active")

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # -----------------------------
    # Relationship with Bot
    # -----------------------------
    bots = relationship(
        "Bot",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # One-to-one
    risk = relationship(
        "Risk",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )