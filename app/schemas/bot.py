from datetime import datetime

from typing import List, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
)


# =====================================================
# CREATE BOT
# =====================================================

class BotCreate(BaseModel):

    name: str

    symbol: str

    timeframe: str

    indicators: List[str]

    confirmation_required: int = 2



# =====================================================
# UPDATE BOT
# =====================================================

class BotUpdate(BaseModel):

    name: Optional[str] = None

    symbol: Optional[str] = None

    timeframe: Optional[str] = None

    indicators: Optional[List[str]] = None

    confirmation_required: Optional[int] = None

    status: Optional[str] = None

    enabled: Optional[bool] = None



# =====================================================
# RESPONSE
# =====================================================

class BotResponse(BaseModel):

    id: int

    user_id: int


    # BASIC
    name: str

    symbol: str

    timeframe: str


    # STRATEGY ENGINE
    indicators: List[str]

    confirmation_required: int



    # STATUS

    status: str

    enabled: bool



    # PERFORMANCE

    total_trades: int

    winning_trades: int

    losing_trades: int

    total_profit: str



    # AUDIT

    created_at: datetime


    model_config = ConfigDict(
        from_attributes=True
    )