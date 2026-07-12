from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.dashboard_service import dashboard_service
from app.api.routes.auth import get_current_user

router = APIRouter(tags=["Dashboard"])


@router.get("/")
def get_dashboard(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return dashboard_service.get_dashboard(
        db=db,
        user_id=current_user.id,
    )