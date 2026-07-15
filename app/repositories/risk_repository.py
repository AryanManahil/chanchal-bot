from sqlalchemy.orm import Session

from app.models.risk import Risk


class RiskRepository:

    # =====================================
    # CREATE
    # =====================================

    def create(
        self,
        db: Session,
        risk: Risk,
    ) -> Risk:

        db.add(risk)
        db.commit()
        db.refresh(risk)

        return risk

    # =====================================
    # GET BY ID
    # =====================================

    def get_by_id(
        self,
        db: Session,
        risk_id: int,
    ) -> Risk | None:

        return (
            db.query(Risk)
            .filter(Risk.id == risk_id)
            .first()
        )

    # =====================================
    # GET ALL
    # =====================================

    def get_all(
        self,
        db: Session,
    ) -> list[Risk]:

        return (
            db.query(Risk)
            .order_by(Risk.id.desc())
            .all()
        )

    # =====================================
    # GET USER DEFAULT RISK
    # One risk profile per user
    # =====================================

    def get_by_user(
        self,
        db: Session,
        user_id: int,
    ) -> Risk | None:

        return (
            db.query(Risk)
            .filter(Risk.user_id == user_id)
            .first()
        )

    # =====================================
    # UPDATE
    # =====================================

    def update(
        self,
        db: Session,
        risk: Risk,
    ) -> Risk:

        db.commit()
        db.refresh(risk)

        return risk

    # =====================================
    # DELETE
    # =====================================

    def delete(
        self,
        db: Session,
        risk: Risk,
    ) -> None:

        db.delete(risk)
        db.commit()

    # =====================================
    # ENABLE
    # =====================================

    def enable(
        self,
        db: Session,
        risk: Risk,
    ) -> Risk:

        risk.enabled = True

        db.commit()
        db.refresh(risk)

        return risk

    # =====================================
    # DISABLE
    # =====================================

    def disable(
        self,
        db: Session,
        risk: Risk,
    ) -> Risk:

        risk.enabled = False

        db.commit()
        db.refresh(risk)

        return risk


risk_repository = RiskRepository()