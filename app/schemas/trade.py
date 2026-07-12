from pydantic import BaseModel
from datetime import datetime


# =========================
# CREATE TRADE
# =========================
class TradeCreate(BaseModel):
    user_id: int
    bot_id: int
    symbol: str
    signal: str  # BUY / SELL
    lot: float
    entry_price: float
    sl: float | None = None
    tp: float | None = None


# =========================
# RESPONSE MODEL
# =========================
class TradeResponse(TradeCreate):
    id: int
    status: str
    profit: float
    created_at: datetime

    class Config:
        from_attributes = True


# =========================
# CLOSE TRADE
# =========================
class TradeClose(BaseModel):
    profit: float