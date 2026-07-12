from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.risk_service import risk_service
from app.schemas.risk import RiskUpdate, RiskResponse

router = APIRouter(
    prefix="/risks",
    tags=["Risk Management"],
)


# ==================================================
# GET RISK SETTINGS BY BOT
# ==================================================

@router.get("/{bot_id}", response_model=RiskResponse)
def get_risk(
    bot_id: int,
    db: Session = Depends(get_db),
):

    risk = risk_service.get_by_bot(db, bot_id)

    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk settings not found",
        )

    return risk


# ==================================================
# UPDATE RISK SETTINGS
# ==================================================

@router.put("/{bot_id}")
def update_risk(
    bot_id: int,
    data: RiskUpdate,
    db: Session = Depends(get_db),
):

    risk = risk_service.get_by_bot(db, bot_id)

    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk settings not found",
        )

    return risk_service.update_settings(
        db,
        risk,
        data,
    )


# ==================================================
# VALIDATE TRADE (CRITICAL SAFETY CHECK)
# ==================================================

@router.post("/validate")
def validate_trade(
    bot_id: int,
    signal: str,
    symbol: str,
    db: Session = Depends(get_db),
):

    risk = risk_service.get_by_bot(db, bot_id)

    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk config not found",
        )

    allowed, message = risk_service.validate_trade(
        signal=signal,
        symbol=symbol,
        risk=risk,
    )

    return {
        "allowed": allowed,
        "message": message,
    }


# ==================================================
# CALCULATE LOT SIZE
# ==================================================

@router.post("/calculate-lot")
def calculate_lot(
    balance: float,
    risk_percent: float,
    stop_loss_pips: float,
):

    lot = risk_service.calculate_lot_size(
        balance=balance,
        risk_percent=risk_percent,
        stop_loss_pips=stop_loss_pips,
    )

    return {
        "lot": lot,
    }