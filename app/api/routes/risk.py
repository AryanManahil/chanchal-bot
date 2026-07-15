from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.risk_service import risk_service
from app.schemas.risk import RiskUpdate, RiskResponse
from app.core.security import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/risks",
    tags=["Risk Management"],
)



@router.get(
    "/me",
    response_model=RiskResponse,
)
def get_my_risk(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    risk = risk_service.get_by_user(
        db,
        current_user.id
    )


    if risk is None:

        risk = risk_service.create_default_risk(
            db,
            current_user.id
        )


    return risk



@router.put(
    "/me",
    response_model=RiskResponse,
)
def update_my_risk(
    data: RiskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    risk = risk_service.get_by_user(
        db,
        current_user.id
    )


    if risk is None:

        risk = risk_service.create_default_risk(
            db,
            current_user.id
        )


    return risk_service.update_settings(
        db=db,
        risk=risk,
        data=data,
    )



@router.post(
    "/validate"
)
def validate_trade(
    signal:str,
    symbol:str,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user),
):

    risk = risk_service.get_by_user(
        db,
        current_user.id
    )


    if risk is None:

        risk = risk_service.create_default_risk(
            db,
            current_user.id
        )


    allowed,message = risk_service.validate_trade(
        signal,
        symbol,
        risk
    )


    return {
        "allowed":allowed,
        "message":message
    }



@router.post(
    "/calculate-lot"
)
def calculate_lot(
    balance:float,
    risk_percent:float,
    stop_loss_pips:float,
):

    lot = risk_service.calculate_lot_size(
        balance,
        risk_percent,
        stop_loss_pips
    )


    return {
        "lot":lot
    }