from datetime import datetime
from typing import List, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)



# =====================================================
# CREATE BOT
# =====================================================

class BotCreate(BaseModel):

    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
    )


    description: Optional[str] = Field(
        default=None,
        max_length=255,
    )


    symbol: str = Field(
        ...,
        examples=["XAUUSD"],
    )


    timeframe: str = Field(
        default="M15",
    )


    indicators: List[str] = Field(
        default_factory=list,
        examples=[
            [
                "EMA",
                "RSI",
                "MACD"
            ]
        ],
    )


    confirmation_required: int = Field(
        default=2,
        ge=1,
        le=10,
    )


    # ==============================
    # ATR SETTINGS
    # ==============================

    atr_enabled: bool = True


    atr_period: int = Field(
        default=14,
        ge=1,
    )


    atr_sl_multiplier: float = Field(
        default=2.0,
        gt=0,
    )


    atr_tp_multiplier: float = Field(
        default=3.0,
        gt=0,
    )


    atr_trailing_multiplier: float = Field(
        default=2.0,
        gt=0,
    )


    atr_break_even_multiplier: float = Field(
        default=1.0,
        gt=0,
    )



# =====================================================
# UPDATE BOT
# =====================================================

class BotUpdate(BaseModel):

    name: Optional[str] = None

    description: Optional[str] = None


    symbol: Optional[str] = None

    timeframe: Optional[str] = None


    indicators: Optional[List[str]] = None


    confirmation_required: Optional[int] = None



    # ==============================
    # ATR SETTINGS
    # ==============================

    atr_enabled: Optional[bool] = None


    atr_period: Optional[int] = None


    atr_sl_multiplier: Optional[float] = None


    atr_tp_multiplier: Optional[float] = None


    atr_trailing_multiplier: Optional[float] = None


    atr_break_even_multiplier: Optional[float] = None



    # ==============================
    # CONTROL
    # ==============================

    status: Optional[str] = None


    enabled: Optional[bool] = None


    interval_seconds: Optional[int] = None



# =====================================================
# RESPONSE
# =====================================================

class BotResponse(BaseModel):

    id: int


    user_id: int



    # ==============================
    # BASIC
    # ==============================

    name: str

    description: Optional[str]


    # ==============================
    # MARKET
    # ==============================

    symbol: str

    timeframe: str



    # ==============================
    # STRATEGY
    # ==============================

    indicators: List[str]


    confirmation_required: int



    # ==============================
    # ATR ENGINE
    # ==============================

    atr_enabled: bool


    atr_period: int


    atr_sl_multiplier: float


    atr_tp_multiplier: float


    atr_trailing_multiplier: float


    atr_break_even_multiplier: float



    # ==============================
    # MT5
    # ==============================

    magic_number: int



    # ==============================
    # STATUS
    # ==============================

    status: str


    enabled: bool



    # ==============================
    # SCHEDULER
    # ==============================

    interval_seconds: int


    last_run: Optional[datetime]


    next_run: Optional[datetime]



    # ==============================
    # PERFORMANCE
    # ==============================

    total_trades: int


    winning_trades: int


    losing_trades: int


    total_profit: float



    # ==============================
    # AUDIT
    # ==============================

    created_at: datetime


    updated_at: datetime



    model_config = ConfigDict(
        from_attributes=True
    )