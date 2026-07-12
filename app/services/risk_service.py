from sqlalchemy.orm import Session
import MetaTrader5 as mt5

from app.models.risk import Risk
from app.repositories.risk_repository import risk_repository
from app.services.base_service import BaseService


class RiskService(BaseService):

    def __init__(self):
        super().__init__(risk_repository)

    # ==================================================
    # CRUD METHODS
    # ==================================================

    def create_risk(
        self,
        db: Session,
        risk: Risk,
    ):
        return self.create(db, risk)

    def list_risks(
        self,
        db: Session,
    ):
        return self.list(db)

    def get_risk(
        self,
        db: Session,
        risk_id: int,
    ):
        return self.get(db, risk_id)

    def update_risk(
        self,
        db: Session,
        risk: Risk,
    ):
        return self.update(db, risk)

    def delete_risk(
        self,
        db: Session,
        risk: Risk,
    ):
        return self.delete(db, risk)

    # ==================================================
    # GET RISK BY BOT
    # ==================================================

    def get_by_bot(
        self,
        db: Session,
        bot_id: int,
    ) -> Risk | None:
        return self.repository.get_by_bot(
            db,
            bot_id,
        )

    # ==================================================
    # LIST USER RISK SETTINGS
    # ==================================================

    def list_by_user(
        self,
        db: Session,
        user_id: int,
    ):
        return self.repository.list_by_user(
            db,
            user_id,
        )

    # ==================================================
    # UPDATE SETTINGS
    # ==================================================

    def update_settings(
        self,
        db: Session,
        risk: Risk,
        data,
    ):
        values = data.model_dump(
            exclude_unset=True,
        )

        for key, value in values.items():
            setattr(
                risk,
                key,
                value,
            )

        return self.update(
            db,
            risk,
        )

    # ==================================================
    # ACCOUNT INFORMATION
    # ==================================================

    def get_account_info(self):

        account = mt5.account_info()

        if account is None:
            return None

        return {
            "balance": account.balance,
            "equity": account.equity,
            "margin": account.margin,
            "free_margin": account.margin_free,
            "profit": account.profit,
        }

    # ==================================================
    # CALCULATE LOT SIZE
    # ==================================================

    def calculate_lot_size(
        self,
        balance: float,
        risk_percent: float,
        stop_loss_pips: float,
    ) -> float:

        if stop_loss_pips <= 0:
            return 0.01

        risk_amount = balance * (
            risk_percent / 100
        )

        pip_value = 10.0

        lot = risk_amount / (
            stop_loss_pips * pip_value
        )

        return round(
            max(lot, 0.01),
            2,
        )

    # ==================================================
    # DAILY LOSS CHECK
    # ==================================================

    def check_daily_loss(
        self,
        risk: Risk,
    ) -> bool:

        account = self.get_account_info()

        if account is None:
            return False

        balance = account["balance"]
        equity = account["equity"]

        loss_percent = (
            (balance - equity)
            / balance
        ) * 100

        return (
            loss_percent
            < risk.max_daily_loss_percent
        )

    # ==================================================
    # DAILY PROFIT CHECK
    # ==================================================

    def check_daily_profit(
        self,
        risk: Risk,
    ) -> bool:

        account = self.get_account_info()

        if account is None:
            return False

        balance = account["balance"]
        equity = account["equity"]

        profit_percent = (
            (equity - balance)
            / balance
        ) * 100

        return (
            profit_percent
            < risk.max_daily_profit_percent
        )

    # ==================================================
    # OPEN POSITION CHECK
    # ==================================================

    def check_open_positions(
        self,
        symbol: str,
        risk: Risk,
    ) -> bool:

        positions = mt5.positions_get(
            symbol=symbol,
        )

        if positions is None:
            return True

        return (
            len(positions)
            < risk.max_open_positions
        )

    # ==================================================
    # BUY / SELL FILTER
    # ==================================================

    def check_direction(
        self,
        signal: str,
        risk: Risk,
    ) -> bool:

        if signal == "BUY":
            return risk.allow_buy

        if signal == "SELL":
            return risk.allow_sell

        return False

    # ==================================================
    # VALIDATE TRADE
    # ==================================================

    def validate_trade(
        self,
        signal: str,
        symbol: str,
        risk: Risk,
    ):

        if not risk.enabled:
            return (
                False,
                "Risk module disabled",
            )

        if not self.check_direction(
            signal,
            risk,
        ):
            return (
                False,
                "Direction blocked",
            )

        if not self.check_daily_loss(
            risk,
        ):
            return (
                False,
                "Daily loss exceeded",
            )

        if not self.check_daily_profit(
            risk,
        ):
            return (
                False,
                "Daily profit target reached",
            )

        if not self.check_open_positions(
            symbol,
            risk,
        ):
            return (
                False,
                "Maximum open positions reached",
            )

        return (
            True,
            "Trade allowed",
        )


risk_service = RiskService()