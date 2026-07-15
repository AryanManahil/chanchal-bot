from datetime import datetime, timezone

import MetaTrader5 as mt5

from app.db.database import SessionLocal
from app.models.bot import Bot
from app.mt5.market import MarketData
from app.risk.risk_manager import RiskManager
from app.services.risk_service import risk_service
from app.services.trading_service import TradingService
from app.strategies.strategy_factory import StrategyFactory


class TradingEngine:

    def __init__(self):

        self.market = MarketData()
        self.strategy_factory = StrategyFactory()
        self.risk_manager = RiskManager()
        self.executor = TradingService()

        self.last_signal = {}
        self.last_trade_time = {}

        self.cooldown_seconds = 0

    # =====================================================
    # MAIN LOOP
    # =====================================================

    def run_cycle(self, bot_id: int):

        db = SessionLocal()

        try:

            # ------------------------------------
            # BOT
            # ------------------------------------

            bot = (
                db.query(Bot)
                .filter(Bot.id == bot_id)
                .first()
            )

            if bot is None:
                return {
                    "status": "bot_not_found"
                }

            if not bot.enabled:
                return {
                    "status": "bot_disabled"
                }

            symbol = bot.symbol

            # ------------------------------------
            # RISK
            # ------------------------------------

            risk = risk_service.get_active(
                db,
                bot.user_id,
            )

            if risk is None:
                return {
                    "status": "risk_not_found"
                }

            # ------------------------------------
            # MARKET DATA
            # ------------------------------------

            df = self.market.get_rates(
                symbol,
                self._tf(bot.timeframe),
                300,
            )

            if df is None or df.empty:
                return {
                    "status": "no_market_data"
                }

            # ------------------------------------
            # LOAD STRATEGY
            # ------------------------------------

            strategy = self.strategy_factory.create(
                bot.strategy
            )

            if strategy is None:
                return {
                    "status": "strategy_not_found",
                    "strategy": bot.strategy,
                }

            if not hasattr(strategy, "generate_signal"):
                return {
                    "status": "invalid_strategy",
                    "strategy": bot.strategy,
                }

            # ------------------------------------
            # GENERATE SIGNAL
            # ------------------------------------

            signal = strategy.generate_signal(df)

            if signal == "HOLD":
                return {
                    "status": "hold",
                    "strategy": bot.strategy,
                }

            # ------------------------------------
            # DUPLICATE SIGNAL
            # ------------------------------------
            # ------------------------------------
            # DUPLICATE SIGNAL
            # TEST MODE DISABLED
            # ------------------------------------

            pass


            # ------------------------------------
            # COOLDOWN
            # ------------------------------------

            last_trade = self.last_trade_time.get(symbol)

            if last_trade:

                elapsed = (
                    datetime.now(timezone.utc) - last_trade
                ).total_seconds()

                if elapsed < risk.cooldown_seconds:

                    return {
                        "status": "cooldown",
                        "remaining": round(
                            self.cooldown_seconds - elapsed
                        ),
                    }

            # ------------------------------------
            # RISK CHECK
            # ------------------------------------

            allowed, message = risk_service.validate_trade(
                signal=signal,
                symbol=symbol,
                risk=risk,
            )

            if not allowed:

                return {
                    "status": "trade_blocked",
                    "reason": message,
                }

            # ------------------------------------
            # ACCOUNT
            # ------------------------------------

            account = self.risk_manager.get_account_info()

            if account is None:

                return {
                    "status": "account_unavailable"
                }

            # ------------------------------------
            # LOT SIZE
            # ------------------------------------

            lot = self.risk_manager.calculate_lot_size(
                balance=account["balance"],
                risk=risk,
            )

            # ------------------------------------
            # EXISTING POSITION
            # ------------------------------------

            # Resolve broker symbol before position check

            broker_symbol = self.market._resolve_symbol(
                symbol
            )

            positions = mt5.positions_get(
                symbol=broker_symbol
            )

            if positions:
                return {
                    "status": "position_exists",
                    "symbol": broker_symbol,
                    "count": len(positions),
                }
            # ------------------------------------
            # EXECUTE ORDER
            # ------------------------------------

            order = self.executor.place_order(
                symbol=symbol,
                signal=signal,
                lot=lot,
                sl_pips=risk.stop_loss_pips,
                tp_pips=risk.take_profit_pips,
            )

            if (
                    order is None
                    or order.get("retcode") != mt5.TRADE_RETCODE_DONE
            ):
                return {
                    "status": "order_failed",
                    "retcode": order.get("retcode") if order else None,
                    "comment": order.get("comment") if order else None,
                }


            # ------------------------------------
            # SAVE MEMORY
            # ------------------------------------

            if order.get("retcode") == mt5.TRADE_RETCODE_DONE:
                self.last_signal[symbol] = signal

                self.last_trade_time[symbol] = datetime.now(
                    timezone.utc
                )

            return {
                "status": "trade_executed",
                "strategy": bot.strategy,
                "symbol": symbol,
                "signal": signal,
                "lot": lot,
                "order": order,
            }

        except Exception as ex:

            return {
                "status": "error",
                "message": str(ex),
            }

        finally:

            db.close()

    # =====================================================
    # TIMEFRAME
    # =====================================================

    @staticmethod
    def _tf(tf: str):

        mapping = {
            "M1": mt5.TIMEFRAME_M1,
            "M5": mt5.TIMEFRAME_M5,
            "M15": mt5.TIMEFRAME_M15,
            "M30": mt5.TIMEFRAME_M30,
            "H1": mt5.TIMEFRAME_H1,
            "H4": mt5.TIMEFRAME_H4,
            "D1": mt5.TIMEFRAME_D1,
        }

        return mapping.get(
            tf,
            mt5.TIMEFRAME_M15,
        )