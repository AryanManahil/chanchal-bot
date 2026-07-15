from fastapi import APIRouter

from app.api.routes.auth import router as auth_router
from app.api.routes.bot import router as bot_router
from app.api.routes.trade import router as trade_router
from app.api.routes.signal import router as signal_router
from app.api.routes.risk import router as risk_router
from app.api.routes.dashboard import router as dashboard_router
from app.api.routes.user import router as user_router


router = APIRouter()


router.include_router(
    auth_router,
    prefix="/auth"
)


router.include_router(
    bot_router,
    prefix="/bots"
)


router.include_router(
    trade_router,
    prefix="/trades"
)


router.include_router(
    signal_router,
    prefix="/signals"
)


# Risk
router.include_router(
    risk_router
)


router.include_router(
    dashboard_router,
    prefix="/dashboard"
)


router.include_router(
    user_router,
    prefix="/users"
)