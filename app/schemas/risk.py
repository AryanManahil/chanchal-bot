from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)



# =====================================================
# ENUM
# =====================================================

class RiskMode(str, Enum):

    DYNAMIC = "DYNAMIC"

    FIXED = "FIXED"



# =====================================================
# BASE
# =====================================================

class RiskBase(BaseModel):


    # =================================================
    # GLOBAL
    # =================================================

    enabled: bool = True



    # =================================================
    # MONEY MANAGEMENT
    # =================================================

    risk_mode: RiskMode = (
        RiskMode.DYNAMIC
    )


    risk_percent: float = Field(
        default=1.0,
        ge=0.1,
        le=100,
    )


    fixed_lot: Optional[float] = Field(
        default=None,
        gt=0,
    )


    min_lot: float = Field(
        default=0.01,
        gt=0,
    )


    max_lot: float = Field(
        default=5.0,
        gt=0,
    )



    # =================================================
    # TRADE LIMITS
    # =================================================

    max_open_positions: int = Field(
        default=1,
        ge=1,
    )


    max_trades_per_day: int = Field(
        default=5,
        ge=1,
    )


    cooldown_seconds: int = Field(
        default=300,
        ge=0,
    )



    # =================================================
    # ACCOUNT PROTECTION
    # =================================================

    max_daily_loss_percent: float = Field(
        default=3.0,
        gt=0,
    )


    max_daily_profit_percent: float = Field(
        default=10.0,
        gt=0,
    )


    max_drawdown_percent: float = Field(
        default=15.0,
        gt=0,
    )



    # =================================================
    # TRADE DIRECTION FILTER
    # =================================================

    allow_buy: bool = True


    allow_sell: bool = True



    # =================================================
    # MARKET FILTER
    # =================================================

    allow_news_trading: bool = False


    trading_session: str = "ALL"



    # =================================================
    # EMERGENCY
    # =================================================

    close_all_on_daily_loss: bool = True


    disable_bot_on_daily_loss: bool = True


    close_all_on_disconnect: bool = True




# =====================================================
# CREATE
# =====================================================

class RiskCreate(
    RiskBase
):
    pass




# =====================================================
# UPDATE
# =====================================================

class RiskUpdate(
    BaseModel
):

    enabled: Optional[bool] = None


    risk_mode: Optional[RiskMode] = None


    risk_percent: Optional[float] = None


    fixed_lot: Optional[float] = None


    min_lot: Optional[float] = None


    max_lot: Optional[float] = None



    max_open_positions: Optional[int] = None


    max_trades_per_day: Optional[int] = None


    cooldown_seconds: Optional[int] = None



    max_daily_loss_percent: Optional[float] = None


    max_daily_profit_percent: Optional[float] = None


    max_drawdown_percent: Optional[float] = None



    allow_buy: Optional[bool] = None


    allow_sell: Optional[bool] = None


    allow_news_trading: Optional[bool] = None


    trading_session: Optional[str] = None



    close_all_on_daily_loss: Optional[bool] = None


    disable_bot_on_daily_loss: Optional[bool] = None


    close_all_on_disconnect: Optional[bool] = None



# =====================================================
# RESPONSE
# =====================================================

class RiskResponse(
    RiskBase
):

    id: int

    user_id: int


    created_at: datetime


    updated_at: datetime



    model_config = ConfigDict(
        from_attributes=True
    )



# =====================================================
# TRADE VALIDATION RESPONSE
# =====================================================

class TradeValidationResponse(
    BaseModel
):

    allowed: bool

    message: str



# =====================================================
# LOT CALCULATION RESPONSE
# =====================================================

class LotCalculationResponse(
    BaseModel
):

    lot: float