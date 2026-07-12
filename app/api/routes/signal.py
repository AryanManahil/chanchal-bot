from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.signal_service import signal_service
from app.schemas.signal import SignalResponse

router = APIRouter(
    tags=["Signals"]
)


# ==================================================
# GENERATE SIGNAL (MANUAL TRIGGER)
# ==================================================

@router.post("/generate")
def generate_signal(
    bot_id: int,
    db: Session = Depends(get_db),
):

    signal = signal_service.generate(bot_id, db)

    if not signal:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Signal generation failed",
        )

    return signal


# ==================================================
# GET LATEST SIGNAL
# ==================================================

@router.get("/latest/{bot_id}")
def latest_signal(
    bot_id: int,
    db: Session = Depends(get_db),
):

    return signal_service.get_latest(db, bot_id)


# ==================================================
# SIGNAL HISTORY
# ==================================================

@router.get("/history/{bot_id}")
def signal_history(
    bot_id: int,
    db: Session = Depends(get_db),
):

    return signal_service.history(db, bot_id)


# ==================================================
# ALL SIGNALS (USER)
# ==================================================

@router.get("")
def get_all_signals(
    user_id: int,
    db: Session = Depends(get_db),
):

    return signal_service.list_by_user(db, user_id)