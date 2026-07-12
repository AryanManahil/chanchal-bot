import MetaTrader5 as mt5
from datetime import datetime, timedelta

from app.mt5.market import MarketData
from app.strategies.ema_rsi import EMARsiStrategy
from app.risk.risk_manager import RiskManager
from app.services.trading_service import TradingService


class TradingEngine:

    def __init__(self):
        self.market = MarketData()
        self.strategy = EMARsiStrategy()
        self.risk = RiskManager()
        self.executor = TradingService()

        # -------------------------
        # TRADE CONTROL MEMORY
        # -------------------------
        self.last_signal = {}
        self.last_trade_time = {}

        self.cooldown_seconds = 300  # 5 min cooldown

    # =========================
    # MAIN ENTRY (BOT-BASED)
    # =========================
    def run_cycle(self, bot):

        if bot is None:
            return {"status": "error", "reason": "bot is None"}

        symbol = bot.symbol

        df = self.market.get_rates(
            symbol,
            self._tf(bot.timeframe),
            200
        )

        if df is None or df.empty:
            return {"status": "no_data"}

        signal = self.strategy.generate_signal(df)

        # -------------------------
        # 1. FILTER NO SIGNAL
        # -------------------------
        if signal not in ["BUY", "SELL"]:
            return {"status": "hold"}

        # -------------------------
        # 2. DUPLICATE SIGNAL BLOCK
        # -------------------------
        if self.last_signal.get(symbol) == signal:
            return {"status": "duplicate_signal_blocked"}

        # -------------------------
        # 3. COOLDOWN CHECK
        # -------------------------
        last_time = self.last_trade_time.get(symbol)

        if last_time:
            if (datetime.utcnow() - last_time).seconds < self.cooldown_seconds:
                return {"status": "cooldown_active"}

        # -------------------------
        # 4. RISK CHECK
        # -------------------------
        account = self.risk.get_account_info()
        if not account:
            return {"status": "risk_error"}

        balance = account["balance"]

        lot = self.risk.calculate_lot_size(
            balance=balance,
            risk_percent=bot.risk_percent,
            stop_loss_pips=bot.stop_loss_pips
        )

        # -------------------------
        # 5. POSITION CHECK (VERY IMPORTANT)
        # -------------------------
        positions = mt5.positions_get(symbol=symbol)

        if positions and len(positions) > 0:
            return {"status": "position_already_open"}

        # -------------------------
        # 6. EXECUTE TRADE
        # -------------------------
        order = self.executor.place_order(
            symbol,
            signal,
            lot,
            sl_pips=bot.stop_loss_pips,
            tp_pips=bot.take_profit_pips
        )

        # -------------------------
        # 7. UPDATE STATE
        # -------------------------
        self.last_signal[symbol] = signal
        self.last_trade_time[symbol] = datetime.utcnow()

        return {
            "status": "trade_executed",
            "signal": signal,
            "order": order
        }

    # =========================
    # TIMEFRAME MAPPER
    # =========================
    def _tf(self, tf: str):

        mapping = {
            "M1": mt5.TIMEFRAME_M1,
            "M5": mt5.TIMEFRAME_M5,
            "M15": mt5.TIMEFRAME_M15,
            "H1": mt5.TIMEFRAME_H1,
        }

        return mapping.get(tf, mt5.TIMEFRAME_M15)