from contextlib import asynccontextmanager

import MetaTrader5 as mt5
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.mt5.connection import MT5Connection
from app.mt5.market import MarketData
from app.mt5.utils import validate_symbol


# ==========================================================
# GLOBAL SERVICES
# ==========================================================
mt5_conn = MT5Connection()
market = MarketData()


# ==========================================================
# APPLICATION LIFESPAN
# ==========================================================
@asynccontextmanager
async def lifespan(app: FastAPI):

    print("🚀 Starting Chanchal Forex Bot...")

    if mt5_conn.connect():

        symbol = "EURUSD"

        if validate_symbol(symbol):

            try:
                df = market.get_rates(
                    symbol,
                    mt5.TIMEFRAME_M15,
                    50,
                )

                if df is not None:
                    print("✅ MT5 connected successfully")
                    print("📊 Sample market data loaded:")
                    print(df.tail())

            except Exception as ex:
                print(ex)

    else:
        print("❌ MT5 connection failed")

    yield

    print("🛑 Shutting down...")

    mt5_conn.shutdown()


# ==========================================================
# FASTAPI
# ==========================================================
app = FastAPI(
    title="Chanchal Forex Bot",
    version="1.0.0",
    lifespan=lifespan,
    swagger_ui_init_oauth={
        "usePkceWithAuthorizationCodeGrant": False,
    },
)


# ==========================================================
# CORS
# ==========================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================================
# ROUTES
# ==========================================================
app.include_router(
    router,
    prefix="/api/v1"
)

# ==========================================================
# ROOT
# ==========================================================
@app.get("/")
def home():
    return {
        "status": "running",
        "bot": "chanchal-bot",
    }


# ==========================================================
# HEALTH
# ==========================================================
@app.get("/health")
def health():
    return {
        "status": "ok",
        "mt5_connected": mt5_conn.is_connected(),
    }