from dataclasses import dataclass
from loguru import logger

import pandas as pd
import ta


# =====================================================
# SIGNAL MODEL
# =====================================================

@dataclass
class ATRSignal:

    signal: str

    price: float

    atr: float

    stop_loss: float

    take_profit: float



# =====================================================
# ATR STRATEGY
# =====================================================

class ATRStrategy:


    def __init__(
        self,
        atr_period: int = 14,
        sl_multiplier: float = 2.0,
        tp_multiplier: float = 4.0,
        ema_period: int = 200,
    ):

        self.atr_period = atr_period

        self.sl_multiplier = (
            sl_multiplier
        )

        self.tp_multiplier = (
            tp_multiplier
        )

        self.ema_period = ema_period



    # =====================================================
    # GENERATE SIGNAL
    # =====================================================

    def generate(
        self,
        candles: pd.DataFrame,
    ) -> ATRSignal | None:


        if len(candles) < self.ema_period:

            logger.warning(
                "Not enough candles"
            )

            return None



        df = candles.copy()



        # -------------------------------
        # ATR
        # -------------------------------

        df["atr"] = ta.volatility.AverageTrueRange(
            high=df["high"],
            low=df["low"],
            close=df["close"],
            window=self.atr_period,
        ).average_true_range()



        # -------------------------------
        # EMA TREND
        # -------------------------------

        df["ema"] = (
            df["close"]
            .ewm(
                span=self.ema_period,
                adjust=False,
            )
            .mean()
        )



        current = df.iloc[-1]


        price = float(
            current.close
        )

        atr = float(
            current.atr
        )

        ema = float(
            current.ema
        )



        if atr <= 0:

            logger.warning(
                "Invalid ATR"
            )

            return None



        # =====================================================
        # ENTRY LOGIC
        # =====================================================

        signal = "HOLD"



        # BUY TREND

        if price > ema:

            signal = "BUY"



        # SELL TREND

        elif price < ema:

            signal = "SELL"



        else:

            signal = "HOLD"



        if signal == "HOLD":

            return ATRSignal(
                signal="HOLD",
                price=price,
                atr=atr,
                stop_loss=0,
                take_profit=0,
            )



        # =====================================================
        # ATR SL / TP
        # =====================================================

        if signal == "BUY":


            stop_loss = (
                price -
                (
                    atr *
                    self.sl_multiplier
                )
            )


            take_profit = (
                price +
                (
                    atr *
                    self.tp_multiplier
                )
            )



        else:


            stop_loss = (
                price +
                (
                    atr *
                    self.sl_multiplier
                )
            )


            take_profit = (
                price -
                (
                    atr *
                    self.tp_multiplier
                )
            )



        logger.info(
            f"""
=================================

ATR SIGNAL

Signal      : {signal}

Price       : {price}

ATR         : {atr}

Stop Loss   : {stop_loss}

Take Profit : {take_profit}

=================================
"""
        )



        return ATRSignal(

            signal=signal,

            price=price,

            atr=atr,

            stop_loss=stop_loss,

            take_profit=take_profit,

        )



# =====================================================
# SINGLETON
# =====================================================

atr_strategy = ATRStrategy()