from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import user_repository
from app.schemas.user import UserUpdate
from app.services.base_service import BaseService


class UserService(BaseService):

    def __init__(self):
        super().__init__(user_repository)

    # ==================================================
    # GET USER
    # ==================================================

    def get_user(
        self,
        db: Session,
        user_id: int,
    ) -> User:

        user = self.repository.get_by_id(
            db,
            user_id,
        )

        if user is None:
            raise ValueError("User not found")

        return user

    # ==================================================
    # GET USER BY EMAIL
    # ==================================================

    def get_by_email(
        self,
        db: Session,
        email: str,
    ) -> User | None:

        return self.repository.get_by_email(
            db,
            email,
        )

    # ==================================================
    # LIST USERS
    # ==================================================

    def list_users(
        self,
        db: Session,
    ):
        return self.list(db)

    # ==================================================
    # UPDATE PROFILE
    # ==================================================

    def update_user(
        self,
        db: Session,
        user_id: int,
        data: UserUpdate,
    ):

        user = self.get_user(
            db,
            user_id,
        )

        return self.repository.update(
            db,
            user,
            data,
        )

    # ==================================================
    # CHANGE PLAN
    # ==================================================

    def change_plan(
        self,
        db: Session,
        user_id: int,
        plan: str,
    ):

        user = self.get_user(
            db,
            user_id,
        )

        data = UserUpdate(
            plan=plan,
        )

        return self.repository.update(
            db,
            user,
            data,
        )

    # ==================================================
    # ACTIVATE USER
    # ==================================================

    def activate(
        self,
        db: Session,
        user_id: int,
    ):

        user = self.get_user(
            db,
            user_id,
        )

        data = UserUpdate(
            status="active",
        )

        return self.repository.update(
            db,
            user,
            data,
        )

    # ==================================================
    # SUSPEND USER
    # ==================================================

    def suspend(
        self,
        db: Session,
        user_id: int,
    ):

        user = self.get_user(
            db,
            user_id,
        )

        data = UserUpdate(
            status="suspended",
        )

        return self.repository.update(
            db,
            user,
            data,
        )

    # ==================================================
    # DELETE USER
    # ==================================================

    def delete_user(
        self,
        db: Session,
        user_id: int,
    ):

        user = self.get_user(
            db,
            user_id,
        )

        self.delete(
            db,
            user,
        )

        return {
            "message": "User deleted",
        }


user_service = UserService()