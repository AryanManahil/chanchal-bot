from pydantic import BaseModel, ConfigDict


class RiskCreate(BaseModel):
    risk_percent: float
    stop_loss_pips: float
    take_profit_pips: float


class RiskUpdate(BaseModel):
    risk_percent: float | None = None
    stop_loss_pips: float | None = None
    take_profit_pips: float | None = None
    max_daily_loss_percent: float | None = None
    max_trades_per_day: int | None = None


class RiskResponse(BaseModel):
    id: int
    user_id: int
    bot_id: int

    risk_percent: float

    stop_loss_pips: float
    take_profit_pips: float

    max_daily_loss_percent: float
    max_trades_per_day: int

    model_config = ConfigDict(from_attributes=True)