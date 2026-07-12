from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository[User]):

    def __init__(self):
        super().__init__(User)

    # ==================================================
    # CREATE
    # ==================================================

    def create(
        self,
        db: Session,
        user: User,
    ) -> User:

        return super().create(
            db,
            user,
        )

    # ==================================================
    # GET BY EMAIL
    # ==================================================

    def get_by_email(
        self,
        db: Session,
        email: str,
    ) -> User | None:

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    # ==================================================
    # GET ALL
    # ==================================================

    def get_all(
        self,
        db: Session,
    ):

        return (
            db.query(User)
            .order_by(User.id.desc())
            .all()
        )

    # ==================================================
    # UPDATE
    # ==================================================

    def update(
        self,
        db: Session,
        user: User,
    ) -> User:

        return super().update(
            db,
            user,
        )

    # ==================================================
    # DELETE
    # ==================================================

    def delete(
        self,
        db: Session,
        user: User,
    ):

        return super().delete(
            db,
            user,
        )


user_repository = UserRepository()