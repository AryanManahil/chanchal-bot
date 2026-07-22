from dataclasses import dataclass

import pandas as pd
import pandas_ta as ta

from loguru import logger


# =====================================================
# ATR RESULT
# =====================================================

@dataclass
class ATRLevels:

    atr: float

    stop_loss: float

    take_profit: float

    trailing_stop: float

    break_even: float



# =====================================================
# ATR SERVICE
# =====================================================

class ATRService:


    # =================================================
    # CALCULATE ATR LEVELS
    # =================================================

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        risk,
    ) -> ATRLevels:


        if df is None or df.empty:

            raise ValueError(
                "Market dataframe empty"
            )


        if not risk.atr_enabled:

            raise ValueError(
                "ATR disabled"
            )



        # =============================================
        # ATR PERIOD
        # =============================================

        period = (
            risk.atr_period
            or 14
        )



        atr_series = ta.atr(
            high=df["high"],
            low=df["low"],
            close=df["close"],
            length=period,
        )



        if atr_series is None:

            raise Exception(
                "ATR calculation failed"
            )



        atr = float(
            atr_series.iloc[-1]
        )



        if pd.isna(atr) or atr <= 0:

            raise Exception(
                "Invalid ATR value"
            )



        # =============================================
        # ATR MULTIPLIERS
        # =============================================


        stop_loss = (
            atr *
            risk.atr_sl_multiplier
        )


        take_profit = (
            atr *
            risk.atr_tp_multiplier
        )



        trailing_stop = (
            atr *
            risk.atr_trailing_multiplier
            if risk.trailing_stop
            else 0
        )



        break_even = (
            atr *
            risk.atr_break_even_multiplier
            if risk.break_even
            else 0
        )



        logger.info(
            f"""
==============================

ATR SERVICE

ATR:
{atr}

Period:
{period}

SL:
{stop_loss}

TP:
{take_profit}

Trailing:
{trailing_stop}

Break Even:
{break_even}

==============================
"""
        )



        return ATRLevels(

            atr=atr,

            stop_loss=stop_loss,

            take_profit=take_profit,

            trailing_stop=trailing_stop,

            break_even=break_even,

        )



# =====================================================
# SINGLETON
# =====================================================

atr_service = ATRService()