from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(255), unique=True, index=True, nullable=False)

    password_hash = Column(String(255), nullable=False)

    plan = Column(String(20), default="free")
    # free / pro / enterprise

    status = Column(String(20), default="active")
    # active / suspended

    created_at = Column(DateTime(timezone=True), server_default=func.now())