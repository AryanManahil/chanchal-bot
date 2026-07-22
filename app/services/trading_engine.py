from datetime import datetime, timezone

import MetaTrader5 as mt5
from loguru import logger

from app.db.database import SessionLocal
from app.models.bot import Bot

from app.mt5.market import MarketData

from app.services.risk_service import risk_service
from app.services.trading_service import TradingService

from app.services.atr_service import atr_service

from app.services.position_manager import position_manager

from app.risk.risk_manager import RiskManager

from app.strategies.strategy_factory import StrategyFactory


class TradingEngine:

    def __init__(self):

        self.market = MarketData()

        self.executor = TradingService()

        self.risk_manager = RiskManager()

        self.last_trade_time = {}

        self.last_signal = {}

    # =====================================================
    # MAIN CYCLE
    # =====================================================

    def run_cycle(
            self,
            bot_id: int
    ):

        db = SessionLocal()

        try:

            bot = self._get_active_bot(
                db,
                bot_id,
            )

            if isinstance(bot, dict):
                return bot

            symbol = bot.symbol

            # -----------------------------
            # Risk
            # -----------------------------

            risk = self._get_user_risk(
                db,
                bot.user_id,
            )

            if isinstance(risk, dict):
                return risk

            # -----------------------------
            # Market Data
            # -----------------------------

            df = self._get_market_data(
                symbol,
                bot.timeframe,
            )

            if isinstance(df, dict):
                return df

            # =====================================================
            # STRATEGY
            # =====================================================

            strategy = StrategyFactory.create(
                indicators=bot.indicators or [],
                confirmation_required=bot.confirmation_required or 1,
            )

            if strategy is None:
                return {
                    "status": "strategy_missing",
                }

            strategy_result = strategy.generate_signal(
                df=df,
                timeframe=bot.timeframe,
            )

            trade_signal = strategy_result["signal"]
            confidence = strategy_result["confidence"]
            reason = strategy_result.get("reason")

            logger.info(
                f"""
            =========================================
            BOT ID      : {bot.id}

            SYMBOL      : {symbol}

            TIMEFRAME   : {bot.timeframe}

            SIGNAL      : {trade_signal}

            CONFIDENCE  : {confidence}%

            RESULT
            {strategy_result}

            =========================================
            """
            )

            if trade_signal == "HOLD":
                logger.info(
                    f"""
            =========================================
            NO TRADE

            Reason      : {reason}

            Confidence  : {confidence}%

            Buy Score   : {strategy_result.get("buy_score")}

            Sell Score  : {strategy_result.get("sell_score")}

            =========================================
            """
                )

                return {
                    "status": "hold",
                    "signal": strategy_result,
                }
            # -----------------------------
            # Cooldown
            # -----------------------------

            if self._cooldown(
                    symbol,
                    risk.cooldown_seconds
            ):
                return {
                    "status": "cooldown"
                }

            # =====================================================
            # RISK VALIDATION
            # =====================================================

            trade_signal = strategy_result["signal"]

            allowed, reason = risk_service.validate_trade(
                signal=trade_signal,
                symbol=symbol,
                risk=risk,
            )

            if not allowed:
                logger.info(
                    f"""
            =========================================
            TRADE BLOCKED

            Bot ID      : {bot.id}
            Symbol      : {symbol}
            Signal      : {trade_signal}
            Reason      : {reason}

            =========================================
            """
                )

                return {
                    "status": "blocked",
                    "signal": strategy_result,
                    "reason": reason,
                }

            # -----------------------------
            # Existing Position
            # -----------------------------

            if position_manager.get_positions(
                    symbol
            ):
                return {
                    "status": "position_exists"
                }

            # -----------------------------
            # ATR LEVELS
            # -----------------------------

            levels = atr_service.calculate(
                df=df,
                risk=risk
            )

            logger.info(
                f"""
ATR RESULT

ATR:
{levels.atr}

SL:
{levels.stop_loss}

TP:
{levels.take_profit}

"""
            )

            # -----------------------------
            # Lot
            # -----------------------------

            account = (
                self.risk_manager
                .get_account_info()
            )

            lot = risk_service.calculate_lot_size(
                balance=account["balance"],
                risk=risk,
                stop_loss_distance=levels.stop_loss,
                symbol=symbol,
            )

            # -----------------------------
            # Execute
            # -----------------------------

            order = self.executor.place_order(
                symbol=symbol,
                signal=signal,
                lot=lot,
                stop_loss=levels.stop_loss,
                take_profit=levels.take_profit
            )

            if not order:
                return {
                    "status": "order_failed"
                }

            self.last_signal[symbol] = signal

            self.last_trade_time[symbol] = (
                datetime.now(timezone.utc)
            )

            return {

                "status":
                    "trade_executed",

                "symbol":
                    symbol,

                "signal":
                    signal,

                "lot":
                    lot,

                "order":
                    order

            }
        except Exception as e:

            logger.exception(
                f"Engine error {e}"
            )

            return {

                "status": "error",

                "message": str(e)

            }
        finally:

            db.close()

    # =====================================================
    # HELPERS
    # =====================================================

    def _load_bot(
            self,
            db,
            bot_id
    ):

        return (
            db.query(Bot)
            .filter(
                Bot.id == bot_id
            )
            .first()
        )

    def _get_active_bot(
            self,
            db,
            bot_id,
    ):

        bot = (
            db.query(Bot)
            .filter(
                Bot.id == bot_id
            )
            .first()
        )

        if bot is None:
            return {
                "status": "bot_not_found"
            }

        if not bot.enabled:
            return {
                "status": "disabled"
            }

        return bot

    def _get_user_risk(
            self,
            db,
            user_id,
    ):

        risk = risk_service.get_active(
            db,
            user_id,
        )

        if risk is None:
            return {
                "status": "risk_missing",
                "reason": "No active risk profile found",
            }

        return risk

    def _get_market_data(
            self,
            symbol,
            timeframe,
            bars=300,
    ):

        df = self.market.get_rates(
            symbol,
            self._tf(timeframe),
            bars,
        )

        if df is None:
            logger.warning(
                f"No market data for {symbol}"
            )

            return {
                "status": "no_market_data",
                "symbol": symbol,
            }

        if df.empty:
            logger.warning(
                f"Empty market data for {symbol}"
            )

            return {
                "status": "no_market_data",
                "symbol": symbol,
            }

        return df

    def _cooldown(
            self,
            symbol,
            seconds
    ):

        last = self.last_trade_time.get(
            symbol
        )

        if not last:
            return False

        elapsed = (
                datetime.now(timezone.utc)
                -
                last
        ).total_seconds()

        return elapsed < seconds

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
