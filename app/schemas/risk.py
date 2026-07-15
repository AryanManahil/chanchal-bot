from typing import Optional
from datetime import datetime

from pydantic import (
    BaseModel,
    Field,
)


# =====================================================
# ENUM
# =====================================================

class RiskMode(str):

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
    # POSITION SIZE
    # =================================================

    risk_mode: str = Field(
        default="DYNAMIC"
    )


    risk_percent: float = Field(
        default=1.0,
        ge=0.1,
        le=100,
    )


    fixed_lot: Optional[float] = None


    min_lot: float = 0.01


    max_lot: float = 5.0



    # =================================================
    # TRADE PROTECTION
    # =================================================

    stop_loss_pips: float = 30


    take_profit_pips: float = 60


    risk_reward_ratio: float = 2.0


    trailing_stop: bool = False


    trailing_stop_pips: float = 15


    break_even: bool = False


    break_even_pips: float = 10



    # =================================================
    # ACCOUNT PROTECTION
    # =================================================

    max_daily_loss_percent: float = 3


    max_daily_profit_percent: float = 10


    max_drawdown_percent: float = 15


    max_trades_per_day: int = 5


    max_open_positions: int = 1


    cooldown_seconds: int = 300



    # =================================================
    # FILTERS
    # =================================================

    allow_buy: bool = True


    allow_sell: bool = True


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


    risk_mode: Optional[str] = None


    risk_percent: Optional[float] = None


    fixed_lot: Optional[float] = None


    min_lot: Optional[float] = None


    max_lot: Optional[float] = None



    stop_loss_pips: Optional[float] = None


    take_profit_pips: Optional[float] = None


    risk_reward_ratio: Optional[float] = None


    trailing_stop: Optional[bool] = None


    trailing_stop_pips: Optional[float] = None


    break_even: Optional[bool] = None


    break_even_pips: Optional[float] = None



    max_daily_loss_percent: Optional[float] = None


    max_daily_profit_percent: Optional[float] = None


    max_drawdown_percent: Optional[float] = None


    max_trades_per_day: Optional[int] = None


    max_open_positions: Optional[int] = None


    cooldown_seconds: Optional[int] = None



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


    class Config:

        from_attributes = True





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