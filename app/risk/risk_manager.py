import MetaTrader5 as mt5
from loguru import logger


class RiskManager:


    # ==========================================
    # ACCOUNT INFO
    # ==========================================

    def get_account_info(self):

        account = mt5.account_info()

        if account is None:

            logger.error(
                f"MT5 account unavailable: {mt5.last_error()}"
            )

            return None


        return {
            "balance": account.balance,
            "equity": account.equity,
            "profit": account.profit,
        }



    # ==========================================
    # LOT SIZE
    # USER RISK PROFILE BASED
    # ==========================================

    def calculate_lot_size(
        self,
        balance: float,
        risk
    ):


        logger.info(
            f"""
========== RISK PROFILE ==========

Mode:
{risk.risk_mode}

Risk %:
{risk.risk_percent}

Fixed Lot:
{risk.fixed_lot}

Stop Loss:
{risk.stop_loss_pips}

Take Profit:
{risk.take_profit_pips}

Min Lot:
{risk.min_lot}

Max Lot:
{risk.max_lot}

==================================
"""
        )


        # ----------------------------------
        # FIXED LOT MODE
        # ----------------------------------

        if risk.risk_mode.upper() == "FIXED":


            lot = (
                risk.fixed_lot
                if risk.fixed_lot
                else risk.min_lot
            )


            lot = max(
                risk.min_lot,
                lot
            )


            lot = min(
                risk.max_lot,
                lot
            )


            lot = round(
                lot,
                2
            )


            logger.info(
                f"FIXED LOT RESULT: {lot}"
            )


            return lot



        # ----------------------------------
        # DYNAMIC RISK MODE
        # ----------------------------------

        risk_amount = (
            balance *
            (
                risk.risk_percent / 100
            )
        )


        if risk.stop_loss_pips <= 0:

            logger.warning(
                "Invalid SL, using minimum lot"
            )

            return risk.min_lot



        # Standard FX calculation
        pip_value = 10



        lot = (
            risk_amount /
            (
                risk.stop_loss_pips *
                pip_value
            )
        )



        # ----------------------------------
        # LOT LIMIT
        # ----------------------------------

        lot = max(
            risk.min_lot,
            lot
        )


        lot = min(
            risk.max_lot,
            lot
        )


        lot = round(
            lot,
            2
        )



        logger.info(
            f"""
DYNAMIC LOT RESULT

Balance:
{balance}

Risk Amount:
{risk_amount}

Calculated Lot:
{lot}

"""
        )


        return lot



    # ==========================================
    # DAILY LOSS CHECK
    # ==========================================

    def is_daily_loss_allowed(
        self,
        risk
    ):


        account = self.get_account_info()


        if account is None:

            return False



        balance = account["balance"]
        equity = account["equity"]



        if balance <= 0:

            return False



        loss = (
            balance -
            equity
        )



        loss_percent = (
            loss /
            balance
        ) * 100



        logger.info(
            f"""
DAILY LOSS CHECK

Loss:
{loss}

Loss %:
{loss_percent}

Limit:
{risk.max_daily_loss_percent}

"""
        )



        return (
            loss_percent
            <
            risk.max_daily_loss_percent
        )