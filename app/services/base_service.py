from typing import Any

from sqlalchemy.orm import Session


class BaseService:
    """
    Generic CRUD service.

    All entity services inherit from this class.
    """

    def __init__(self, repository):
        self.repository = repository

    # ==================================================
    # CREATE
    # ==================================================

    def create(
        self,
        db: Session,
        obj: Any,
    ):
        return self.repository.create(db, obj)

    # ==================================================
    # GET BY ID
    # ==================================================

    def get(
        self,
        db: Session,
        obj_id: int,
    ):
        return self.repository.get_by_id(db, obj_id)

    # ==================================================
    # LIST ALL
    # ==================================================

    def list(
        self,
        db: Session,
    ):
        return self.repository.get_all(db)

    # ==================================================
    # UPDATE
    # ==================================================

    def update(
        self,
        db: Session,
        obj: Any,
    ):
        return self.repository.update(db, obj)

    # ==================================================
    # DELETE
    # ==================================================

    def delete(
        self,
        db: Session,
        obj: Any,
    ):
        return self.repository.delete(db, obj)

    # ==================================================
    # ALIASES (Backward Compatibility)
    # ==================================================

    def create_item(
        self,
        db: Session,
        obj: Any,
    ):
        return self.create(db, obj)

    def get_item(
        self,
        db: Session,
        obj_id: int,
    ):
        return self.get(db, obj_id)

    def list_items(
        self,
        db: Session,
    ):
        return self.list(db)

    def update_item(
        self,
        db: Session,
        obj: Any,
    ):
        return self.update(db, obj)

    def delete_item(
        self,
        db: Session,
        obj: Any,
    ):
        return self.delete(db, obj)