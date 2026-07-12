from pydantic import BaseModel


class AccountSummary(BaseModel):
    balance: float
    equity: float
    profit: float
    margin: float
    free_margin: float


class BotSummary(BaseModel):
    total: int
    running: int
    stopped: int


class TradeSummary(BaseModel):
    total: int
    open: int
    closed: int
    profit: float
    win_rate: float


class SignalSummary(BaseModel):
    total: int


class DashboardResponse(BaseModel):
    account: AccountSummary
    bots: BotSummary
    trades: TradeSummary
    signals: SignalSummary