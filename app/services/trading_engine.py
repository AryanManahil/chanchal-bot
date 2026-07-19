from datetime import datetime, timezone

import MetaTrader5 as mt5
from loguru import logger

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

        self.risk_manager = RiskManager()

        self.executor = TradingService()

        self.last_signal = {}

        self.last_trade_time = {}


    # =====================================================
    # RUN BOT CYCLE
    # =====================================================

    def run_cycle(
        self,
        bot_id: int
    ):

        db = SessionLocal()

        try:

            # ==================================
            # LOAD BOT
            # ==================================

            bot = (
                db.query(Bot)
                .filter(
                    Bot.id == bot_id
                )
                .first()
            )


            if not bot:

                return {
                    "status": "bot_not_found"
                }


            if not bot.enabled:

                return {
                    "status": "bot_disabled"
                }


            symbol = bot.symbol



            # ==================================
            # RISK
            # ==================================

            risk = risk_service.get_active(
                db,
                bot.user_id
            )


            if not risk:

                return {
                    "status": "risk_not_found"
                }



            # ==================================
            # MARKET DATA
            # ==================================

            df = self.market.get_rates(
                symbol,
                self._tf(
                    bot.timeframe
                ),
                300
            )


            if df is None or df.empty:

                return {
                    "status": "no_market_data"
                }



            # ==================================
            # STRATEGY
            # ==================================

            indicators = (
                bot.indicators
                if bot.indicators
                else []
            )


            strategy = StrategyFactory.create(
                indicators=indicators,
                confirmation_required=
                    bot.confirmation_required or 1
            )


            if strategy is None:

                return {

                    "status":
                    "strategy_not_found",

                    "indicators":
                    indicators

                }



            # ==================================
            # SIGNAL
            # ==================================

            signal = (
                strategy.generate_signal(df)
            )


            logger.info(
                f"""
==============================
BOT : {bot.id}
SYMBOL : {symbol}
INDICATORS : {indicators}
SIGNAL : {signal}
==============================
"""
            )


            if signal == "HOLD":

                return {

                    "status":
                    "hold",

                    "symbol":
                    symbol,

                    "signal":
                    signal

                }



            # ==================================
            # COOLDOWN
            # ==================================

            last_trade = (
                self.last_trade_time
                .get(symbol)
            )


            if last_trade:

                elapsed = (
                    datetime.now(timezone.utc)
                    -
                    last_trade
                ).total_seconds()


                if elapsed < risk.cooldown_seconds:

                    return {

                        "status":
                        "cooldown",

                        "remaining":
                        int(
                            risk.cooldown_seconds
                            -
                            elapsed
                        )

                    }



            # ==================================
            # RISK VALIDATION
            # ==================================

            allowed, reason = (
                risk_service.validate_trade(
                    signal=signal,
                    symbol=symbol,
                    risk=risk
                )
            )


            if not allowed:

                return {

                    "status":
                    "trade_blocked",

                    "reason":
                    reason

                }



            # ==================================
            # ACCOUNT
            # ==================================

            account = (
                self.risk_manager
                .get_account_info()
            )


            if not account:

                return {

                    "status":
                    "account_unavailable"

                }



            # ==================================
            # LOT SIZE
            # ==================================

            lot = (
                self.risk_manager
                .calculate_lot_size(
                    balance=
                    account["balance"],

                    risk=risk
                )
            )



            # ==================================
            # POSITION CHECK
            # ==================================

            if hasattr(
                self.market,
                "resolve_symbol"
            ):

                broker_symbol = (
                    self.market.resolve_symbol(
                        symbol
                    )
                )

            else:

                broker_symbol = (
                    self.market._resolve_symbol(
                        symbol
                    )
                )


            positions = mt5.positions_get(
                symbol=broker_symbol
            )


            if positions:

                return {

                    "status":
                    "position_exists",

                    "symbol":
                    broker_symbol

                }



            # ==================================
            # EXECUTE ORDER
            # ==================================

            order = (
                self.executor.place_order(
                    symbol=symbol,
                    signal=signal,
                    lot=lot,
                    sl_pips=risk.stop_loss_pips,
                    tp_pips=risk.take_profit_pips
                )
            )

            if (
                    not order
                    or order.get("retcode") != mt5.TRADE_RETCODE_DONE
            ):
                return {
                    "status": "order_failed",
                    "retcode": order.get("retcode") if order else None,
                    "comment": order.get("comment") if order else None,
                }

            # ==================================
            # MEMORY
            # ==================================

            self.last_signal[symbol] = signal

            self.last_trade_time[symbol] = (
                datetime.now(timezone.utc)
            )

            return {

                "status":
                "trade_executed",

                "bot_id":
                bot.id,

                "symbol":
                symbol,

                "signal":
                signal,

                "indicators":
                indicators,

                "lot":
                lot,

                "order":
                order

            }
        except Exception as e:

            logger.exception(
                f"TradingEngine error Bot {bot_id}"
            )

            return {

                "status":
                "error",

                "message":
                str(e)

            }


        finally:

            db.close()

    # =====================================================
    # TIMEFRAME
    # =====================================================

    @staticmethod
    def _tf(tf):

        return {

            "M1": mt5.TIMEFRAME_M1,

            "M5": mt5.TIMEFRAME_M5,

            "M15": mt5.TIMEFRAME_M15,

            "M30": mt5.TIMEFRAME_M30,

            "H1": mt5.TIMEFRAME_H1,

            "H4": mt5.TIMEFRAME_H4,

            "D1": mt5.TIMEFRAME_D1,

        }.get(
            tf,
            mt5.TIMEFRAME_M15
        )