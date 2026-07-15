from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.user import (
    UserCreate,
    UserLogin,
    UserResponse,
)
from app.services.auth_service import auth_service
from app.core.security import get_current_user
from app.models.user import User


# ==================================================
# ROUTER
# ==================================================

router = APIRouter(
    tags=["Auth"],
)


# ==================================================
# REGISTER
# ==================================================

@router.post(
    "/register",
    response_model=UserResponse,
)
def register(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    try:
        return auth_service.register(
            db=db,
            user=user,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


# ==================================================
# LOGIN (JSON)
# Used by React Frontend
# POST /auth/login
# ==================================================

@router.post("/login")
def login(
    credentials: UserLogin,
    db: Session = Depends(get_db),
):
    try:
        return auth_service.login(
            db=db,
            credentials=credentials,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )


# ==================================================
# LOGIN (Swagger OAuth2)
# POST /auth/token
# ==================================================

@router.post("/token")
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    credentials = UserLogin(
        email=form_data.username,
        password=form_data.password,
    )

    try:
        return auth_service.login(
            db=db,
            credentials=credentials,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )


# ==================================================
# CURRENT USER PROFILE
# ==================================================

@router.get(
    "/me",
    response_model=UserResponse,
)
def me(
    current_user: User = Depends(get_current_user),
):
    return current_user