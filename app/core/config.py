from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # =========================
    # CORE
    # =========================
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # =========================
    # MT5
    # =========================
    MT5_LOGIN: int
    MT5_PASSWORD: str
    MT5_SERVER: str

    # =========================
    # TRADING SETTINGS
    # =========================
    SYMBOL: str = "EURUSD"
    RISK_PERCENT: float = 1.0

    timeframe: str = "M15"
    stop_loss_pips: float = 30
    take_profit_pips: float = 60

    max_daily_loss_percent: float = 3
    max_trades_per_day: int = 3

    # =========================
    # INFRA
    # =========================
    redis_url: str = "redis://localhost:6379"

    class Config:
        env_file = ".env"


settings = Settings()