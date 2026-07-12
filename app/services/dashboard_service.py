from sqlalchemy.orm import Session
import MetaTrader5 as mt5

from app.models.bot import Bot
from app.models.trade import Trade
from app.models.signal import Signal


class DashboardService:

    def get_dashboard(
        self,
        db: Session,
        user_id: int,
    ):

        account = mt5.account_info()

        bots = (
            db.query(Bot)
            .filter(Bot.user_id == user_id)
            .all()
        )

        trades = (
            db.query(Trade)
            .filter(Trade.user_id == user_id)
            .all()
        )

        signals = (
            db.query(Signal)
            .filter(Signal.user_id == user_id)
            .all()
        )

        open_trades = [
            t for t in trades
            if t.status == "OPEN"
        ]

        closed_trades = [
            t for t in trades
            if t.status == "CLOSED"
        ]

        running_bots = [
            b for b in bots
            if b.status == "running"
        ]

        total_profit = sum(
            t.profit or 0
            for t in closed_trades
        )

        wins = len(
            [
                t
                for t in closed_trades
                if (t.profit or 0) > 0
            ]
        )

        total_closed = len(closed_trades)

        win_rate = (
            round(
                wins * 100 / total_closed,
                2,
            )
            if total_closed
            else 0
        )

        account_data = {
            "balance": 0,
            "equity": 0,
            "profit": 0,
            "margin": 0,
            "free_margin": 0,
        }

        if account:
            account_data = {
                "balance": account.balance,
                "equity": account.equity,
                "profit": account.profit,
                "margin": account.margin,
                "free_margin": account.margin_free,
            }

        return {
            "account": account_data,
            "bots": {
                "total": len(bots),
                "running": len(running_bots),
                "stopped": len(bots) - len(running_bots),
            },
            "trades": {
                "total": len(trades),
                "open": len(open_trades),
                "closed": len(closed_trades),
                "profit": total_profit,
                "win_rate": win_rate,
            },
            "signals": {
                "total": len(signals),
            },
        }


dashboard_service = DashboardService()