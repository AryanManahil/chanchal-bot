from pydantic import BaseModel
from datetime import datetime


# =========================
# CREATE SIGNAL
# =========================
class SignalCreate(BaseModel):
    bot_id: int
    symbol: str
    signal: str  # BUY / SELL
    price: float


# =========================
# RESPONSE SIGNAL
# =========================
class SignalResponse(SignalCreate):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True