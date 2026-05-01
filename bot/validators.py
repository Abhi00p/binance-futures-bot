def validate_symbol(symbol: str) -> str:
    """Ensures symbol is uppercase and looks valid."""
    symbol = symbol.upper().strip()
    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT-M futures pairs are supported (e.g., BTCUSDT).")
    return symbol

def validate_quantity(qty: float) -> float:
    """Ensures quantity is positive."""
    if qty <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return qty

def validate_price(price: float) -> float:
    """Ensures price is positive."""
    if price <= 0:
        raise ValueError("Price must be greater than 0.")
    return price
