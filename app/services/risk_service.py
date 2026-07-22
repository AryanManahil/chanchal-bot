from sqlalchemy.orm import Session
import MetaTrader5 as mt5

from app.models.risk import Risk
from app.repositories.risk_repository import risk_repository
from app.services.base_service import BaseService


class RiskService(BaseService):

    def __init__(self):
        super().__init__(risk_repository)

    # =====================================
    # CRUD
    # =====================================

    def create_risk(
        self,
        db: Session,
        risk: Risk,
    ) -> Risk:

        return self.create(db, risk)

    def get_risk(
        self,
        db: Session,
        risk_id: int,
    ) -> Risk | None:

        return self.get(db, risk_id)

    def list_risks(
        self,
        db: Session,
    ):

        return self.list(db)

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

    # =====================================
    # USER DEFAULT RISK
    # =====================================

    def get_by_user(
        self,
        db: Session,
        user_id: int,
    ) -> Risk | None:

        return self.repository.get_by_user(
            db,
            user_id,
        )

    def create_default_risk(
        self,
        db: Session,
        user_id: int,
    ) -> Risk:

        risk = self.get_by_user(
            db,
            user_id,
        )

        if risk:
            return risk

        risk = Risk(
            user_id=user_id,
        )

        return self.create(
            db,
            risk,
        )

    # =====================================
    # UPDATE SETTINGS
    # =====================================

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

    # =====================================
    # MT5 ACCOUNT
    # =====================================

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

    # =====================================
    # LOT SIZE
    # =====================================

    def calculate_lot_size(
            self,
            balance: float,
            risk: Risk,
            stop_loss_distance: float,
            symbol: str,
    ) -> float:

        # =====================================
        # FIXED LOT
        # =====================================

        if risk.risk_mode.upper() == "FIXED":

            if risk.fixed_lot:
                return round(
                    risk.fixed_lot,
                    2
                )

        # =====================================
        # VALIDATION
        # =====================================

        if stop_loss_distance <= 0:
            return risk.min_lot

        # =====================================
        # MONEY RISK
        # =====================================

        risk_amount = (
                balance *
                risk.risk_percent /
                100
        )

        # =====================================
        # MT5 SYMBOL INFO
        # =====================================

        info = mt5.symbol_info(
            symbol
        )

        if info is None:
            return risk.min_lot

        tick_value = (
            info.trade_tick_value
        )

        tick_size = (
            info.trade_tick_size
        )

        if tick_value <= 0 or tick_size <= 0:
            return risk.min_lot

        # =====================================
        # VALUE PER PRICE MOVE
        # =====================================

        loss_per_lot = (
                               stop_loss_distance /
                               tick_size
                       ) * tick_value

        if loss_per_lot <= 0:
            return risk.min_lot

        lot = (
                risk_amount /
                loss_per_lot
        )

        # =====================================
        # LIMITS
        # =====================================

        lot = max(
            lot,
            risk.min_lot
        )

        lot = min(
            lot,
            risk.max_lot
        )

        return round(
            lot,
            2
        )

    # =====================================
    # DAILY LOSS
    # =====================================

    def check_daily_loss(
        self,
        risk: Risk,
    ) -> bool:

        account = self.get_account_info()

        if account is None:
            return False

        loss_percent = (
            (
                account["balance"]
                - account["equity"]
            )
            / account["balance"]
        ) * 100

        return (
            loss_percent
            < risk.max_daily_loss_percent
        )

    # =====================================
    # DAILY PROFIT
    # =====================================

    def check_daily_profit(
        self,
        risk: Risk,
    ) -> bool:

        account = self.get_account_info()

        if account is None:
            return False

        profit_percent = (
            (
                account["equity"]
                - account["balance"]
            )
            / account["balance"]
        ) * 100

        return (
            profit_percent
            < risk.max_daily_profit_percent
        )

    # =====================================
    # OPEN POSITIONS
    # =====================================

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

    # =====================================
    # BUY / SELL FILTER
    # =====================================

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

    # =====================================
    # VALIDATE TRADE
    # =====================================

    def validate_trade(
        self,
        signal: str,
        symbol: str,
        risk: Risk,
    ):

        if not risk.enabled:
            return False, "Risk module disabled"

        if not self.check_direction(
            signal,
            risk,
        ):
            return False, "Direction blocked"

        if not self.check_daily_loss(
            risk,
        ):
            return False, "Daily loss exceeded"

        if not self.check_daily_profit(
            risk,
        ):
            return False, "Daily profit reached"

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

    # =====================================
    # ACTIVE RISK FOR BOT
    # =====================================

    def get_active(
            self,
            db: Session,
            user_id: int,
    ) -> Risk:

        risk = self.get_by_user(
            db,
            user_id,
        )

        if risk is None:
            risk = self.create_default_risk(
                db,
                user_id,
            )

        return risk


risk_service = RiskService()