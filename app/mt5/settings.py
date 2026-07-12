from dotenv import load_dotenv
import os

load_dotenv()

MT5_LOGIN = int(os.getenv("MT5_LOGIN"))
MT5_PASSWORD = os.getenv("MT5_PASSWORD")
MT5_SERVER = os.getenv("MT5_SERVER")

SYMBOL = os.getenv("SYMBOL")
RISK_PERCENT = float(os.getenv("RISK_PERCENT"))