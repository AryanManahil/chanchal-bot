from datetime import datetime
from pydantic import BaseModel, ConfigDict


class BotCreate(BaseModel):
    name: str
    symbol: str
    timeframe: str
    strategy: str


class BotUpdate(BaseModel):
    name: str | None = None
    symbol: str | None = None
    timeframe: str | None = None
    strategy: str | None = None
    status: str | None = None
    enabled: bool | None = None


class BotResponse(BaseModel):
    id: int
    user_id: int

    name: str
    symbol: str
    timeframe: str
    strategy: str

    status: str
    enabled: bool

    total_trades: int
    winning_trades: int
    losing_trades: int
    total_profit: str

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)