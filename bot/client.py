import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from typing import Dict, Any, Optional
from .logging_config import logger

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        if not api_key or not api_secret:
            raise ValueError("API Key and API Secret must be provided")
            
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _request(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.BASE_URL}{endpoint}"
        params = params or {}
        
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}
        
        # Add timestamp and recvWindow
        params['timestamp'] = int(time.time() * 1000)
        params['recvWindow'] = 60000
        
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        params['signature'] = signature
        
        logger.debug(f"Sending {method} request to {endpoint}")
        logger.debug(f"Params (excluding signature): { {k:v for k,v in params.items() if k != 'signature'} }")

        try:
            response = self.session.request(method, url, params=params)
            response.raise_for_status()
            
            data = response.json()
            logger.debug(f"Response: {data}")
            return data
            
        except requests.exceptions.HTTPError as e:
            try:
                error_data = e.response.json()
                msg = f"API Error {error_data.get('code')}: {error_data.get('msg')}"
            except ValueError:
                msg = f"HTTP Error: {e}"
            logger.error(msg)
            raise Exception(msg)
        except requests.exceptions.RequestException as e:
            msg = f"Network Error: {e}"
            logger.error(msg)
            raise Exception(msg)

    def place_order(self, symbol: str, side: str, type: str, quantity: float, price: Optional[float] = None) -> Dict[str, Any]:
        endpoint = "/fapi/v1/order"
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": type,
            "quantity": quantity
        }
        
        if type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancel
            
        return self._request("POST", endpoint, params=params)
