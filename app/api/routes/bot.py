from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.bot_service import bot_service
from app.schemas.bot import BotCreate, BotUpdate
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter(tags=["Bots"])


@router.post("")
def create_bot(
    bot: BotCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.create_bot(
        db=db,
        user_id=current_user.id,
        bot=bot,
    )


@router.get("")
def list_bots(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.list_bots(
        db=db,
        user_id=current_user.id,
    )


@router.get("/{bot_id}")
def get_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    bot = bot_service.get_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )

    if not bot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bot not found",
        )

    return bot


@router.put("/{bot_id}")
def update_bot(
    bot_id: int,
    bot: BotUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.update_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
        bot=bot,
    )


@router.delete("/{bot_id}")
def delete_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.delete_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )


@router.post("/{bot_id}/start")
def start_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.start_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )


@router.post("/{bot_id}/stop")
def stop_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.stop_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )


@router.post("/{bot_id}/restart")
def restart_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    bot_service.stop_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )

    return bot_service.start_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )


@router.patch("/{bot_id}/enable")
def enable_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.enable_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )


@router.patch("/{bot_id}/disable")
def disable_bot(
    bot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bot_service.disable_bot(
        db=db,
        bot_id=bot_id,
        user_id=current_user.id,
    )