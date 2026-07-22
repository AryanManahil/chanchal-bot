from dataclasses import dataclass

from app.indicators.atr import ATRIndicator


@dataclass
class DynamicRiskLevels:
    atr: float
    stop_loss: int
    take_profit: int
    trailing_stop: int
    break_even: int
    profile: str


class DynamicRiskService:
    """
    Dynamic ATR-based risk calculator.

    Conservative
        SL = ATR × 2.0
        TP = ATR × 4.0
        TS = ATR × 1.5
        BE = ATR × 2.0

    Normal
        SL = ATR × 1.5
        TP = ATR × 3.0
        TS = ATR × 1.0
        BE = ATR × 1.2

    Aggressive
        SL = ATR × 1.0
        TP = ATR × 2.0
        TS = ATR × 0.8
        BE = ATR × 1.0
    """

    PROFILES = {
        "CONSERVATIVE": {
            "sl": 2.0,
            "tp": 4.0,
            "ts": 1.5,
            "be": 2.0,
        },
        "NORMAL": {
            "sl": 1.5,
            "tp": 3.0,
            "ts": 1.0,
            "be": 1.2,
        },
        "AGGRESSIVE": {
            "sl": 1.0,
            "tp": 2.0,
            "ts": 0.8,
            "be": 1.0,
        },
    }

    @classmethod
    def calculate(
        cls,
        df,
        profile: str = "NORMAL",
    ) -> DynamicRiskLevels:

        profile = profile.upper()

        if profile not in cls.PROFILES:
            profile = "NORMAL"

        atr_series = ATRIndicator.calculate(df)

        atr = float(atr_series.iloc[-1])

        cfg = cls.PROFILES[profile]

        return DynamicRiskLevels(
            atr=round(atr, 2),
            stop_loss=max(1, int(atr * cfg["sl"])),
            take_profit=max(1, int(atr * cfg["tp"])),
            trailing_stop=max(1, int(atr * cfg["ts"])),
            break_even=max(1, int(atr * cfg["be"])),
            profile=profile,
        )