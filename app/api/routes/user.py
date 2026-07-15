from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.api.routes.auth import get_current_user

router = APIRouter()


# =========================
# GET CURRENT USER PROFILE
# =========================
@router.get("/me")
def get_me(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    return current_user