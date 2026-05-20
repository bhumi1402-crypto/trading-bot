import os
import hmac
import hashlib
import time
import requests
from dotenv import load_dotenv
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()

BASE_URL = "https://testnet.binance.vision/api"

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API key and secret not found in .env file")

        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })
        logger.info("Binance client initialized successfully")

    def _sign(self, params):
        # Create a signature so Binance knows the request is from you
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _get_timestamp(self):
        return int(time.time() * 1000)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        url = f"{BASE_URL}/v3/order"

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": self._get_timestamp()
        }

        # Add price for LIMIT orders
        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"Sending order request: {params}")

        # Sign the request
        params = self._sign(params)

        try:
            response = self.session.post(url, params=params)
            data = response.json()
            logger.info(f"Order response: {data}")

            if response.status_code != 200:
                logger.error(f"API error: {data}")
            return data

        except requests.exceptions.RequestException as e:
            logger.error(f"Network error: {e}")
            raise