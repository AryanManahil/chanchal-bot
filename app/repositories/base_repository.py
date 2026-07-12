from typing import Generic, Type, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):

    def __init__(self, model: Type[ModelType]):
        self.model = model

    # =============================
    # CREATE
    # =============================
    def create(
        self,
        db: Session,
        obj: ModelType,
    ) -> ModelType:

        db.add(obj)
        db.commit()
        db.refresh(obj)

        return obj

    # =============================
    # GET BY ID
    # =============================
    def get_by_id(
        self,
        db: Session,
        id: int,
    ) -> ModelType | None:

        return (
            db.query(self.model)
            .filter(self.model.id == id)
            .first()
        )

    # =============================
    # LIST
    # =============================
    def get_all(
        self,
        db: Session,
    ) -> list[ModelType]:

        return (
            db.query(self.model)
            .all()
        )

    # =============================
    # UPDATE
    # =============================
    def update(
        self,
        db: Session,
        obj: ModelType,
    ) -> ModelType:

        db.commit()
        db.refresh(obj)

        return obj

    # =============================
    # DELETE
    # =============================
    def delete(
        self,
        db: Session,
        obj: ModelType,
    ):

        db.delete(obj)
        db.commit()