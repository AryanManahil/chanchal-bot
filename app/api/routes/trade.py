from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.trade_service import trade_service
from app.schemas.trade import TradeClose
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter(tags=["Trades"])


@router.get("")
def list_trades(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return trade_service.list_trades(
        db=db,
        user_id=current_user.id,
    )


@router.get("/{trade_id}")
def get_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trade = trade_service.get_trade(
        db=db,
        trade_id=trade_id,
        user_id=current_user.id,
    )

    if not trade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trade not found",
        )

    return trade


@router.post("/{trade_id}/close")
def close_trade(
    trade_id: int,
    payload: TradeClose,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return trade_service.close_trade(
        db=db,
        trade_id=trade_id,
        user_id=current_user.id,
        payload=payload,
    )