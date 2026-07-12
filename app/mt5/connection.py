import MetaTrader5 as mt5
from loguru import logger

from app.core.config import settings


class MT5Connection:

    def __init__(self):
        self.connected = False

        # pull config from settings object
        self.login = settings.MT5_LOGIN
        self.password = settings.MT5_PASSWORD
        self.server = settings.MT5_SERVER

    def connect(self):
        """Initialize connection to MT5 terminal"""

        if not mt5.initialize():
            logger.error(f"MT5 initialize failed: {mt5.last_error()}")
            return False

        authorized = mt5.login(
            login=self.login,
            password=self.password,
            server=self.server
        )

        if not authorized:
            logger.error(f"MT5 login failed: {mt5.last_error()}")
            return False

        self.connected = True
        logger.info("MT5 connected successfully")
        return True

    def shutdown(self):
        mt5.shutdown()
        self.connected = False
        logger.info("MT5 connection closed")

    def is_connected(self):
        return self.connected