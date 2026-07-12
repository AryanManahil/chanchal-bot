from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import user_repository
from app.schemas.user import UserCreate, UserLogin
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)


class AuthService:

    # ==================================================
    # REGISTER
    # ==================================================

    def register(
        self,
        db: Session,
        user: UserCreate,
    ):

        existing = user_repository.get_by_email(
            db,
            user.email,
        )

        if existing:
            raise ValueError("Email already registered")

        db_user = User(
            email=user.email,
            password_hash=hash_password(user.password),
            plan="free",
            status="active",
        )

        return user_repository.create(
            db,
            db_user,
        )

    # ==================================================
    # LOGIN
    # ==================================================

    def login(
        self,
        db: Session,
        credentials: UserLogin,
    ):

        user = user_repository.get_by_email(
            db,
            credentials.email,
        )

        if user is None:
            raise ValueError(
                "Invalid email or password"
            )

        if user.status != "active":
            raise ValueError(
                "User account is disabled"
            )

        if not verify_password(
            credentials.password,
            user.password_hash,
        ):
            raise ValueError(
                "Invalid email or password"
            )

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email,
                "plan": user.plan,
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": user,
        }


auth_service = AuthService()