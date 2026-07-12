from fastapi import APIRouter

from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router
from app.api.routes.bots import router as bots_router
from app.api.routes.risks import router as risks_router
from app.api.routes.trades import router as trades_router
from app.api.routes.signals import router as signals_router
from app.api.routes.dashboard import router as dashboard_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth_router)
api_router.include_router(users_router)
api_router.include_router(bots_router)
api_router.include_router(risks_router)
api_router.include_router(trades_router)
api_router.include_router(signals_router)
api_router.include_router(dashboard_router)