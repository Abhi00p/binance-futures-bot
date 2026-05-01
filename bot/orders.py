from typing import Dict, Any
from .client import BinanceFuturesClient
from .logging_config import logger

def place_market_order(client: BinanceFuturesClient, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
    """Places a MARKET order."""
    logger.info(f"Initiating MARKET {side} order for {quantity} {symbol}")
    return client.place_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

def place_limit_order(client: BinanceFuturesClient, symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
    """Places a LIMIT order."""
    logger.info(f"Initiating LIMIT {side} order for {quantity} {symbol} at {price}")
    return client.place_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price
    )
