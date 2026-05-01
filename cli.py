import os
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_symbol, validate_quantity, validate_price
from bot.logging_config import logger

load_dotenv()

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

def get_client() -> BinanceFuturesClient:
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        console.print("[bold red]Error:[/bold red] API credentials not found.")
        console.print("Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file or environment.")
        raise typer.Exit(code=1)
        
    return BinanceFuturesClient(api_key=api_key, api_secret=api_secret)

def display_request_summary(order_type: str, symbol: str, side: str, quantity: float, price: float = None):
    console.print(Panel(
        f"Type: {order_type}\nSymbol: {symbol}\nSide: {side}\nQuantity: {quantity}" + 
        (f"\nPrice: {price}" if price else ""),
        title="[bold blue]Order Request Summary[/bold blue]",
        expand=False
    ))

def display_order_summary(response: dict):
    table = Table(title="Order Confirmation", show_header=True, header_style="bold magenta")
    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")
    
    table.add_row("Order ID", str(response.get("orderId")))
    table.add_row("Symbol", response.get("symbol"))
    table.add_row("Status", response.get("status"))
    table.add_row("Type", response.get("type"))
    table.add_row("Side", response.get("side"))
    table.add_row("Quantity Executed", str(response.get("executedQty")))
    
    if response.get("type") == "MARKET" and response.get("avgPrice"):
        table.add_row("Average Price", str(response.get("avgPrice")))
    elif response.get("type") == "LIMIT":
        table.add_row("Target Price", str(response.get("price")))
        
    console.print(table)
    console.print(Panel.fit("[bold green]Order placed successfully![/bold green]"))

@app.command()
def market(
    symbol: str = typer.Option(..., prompt=True, help="Trading pair (e.g. BTCUSDT)"),
    side: str = typer.Option(..., prompt=True, help="BUY or SELL"),
    quantity: float = typer.Option(..., prompt=True, help="Order quantity")
):
    """Place a MARKET order on Binance Futures Testnet."""
    try:
        symbol = validate_symbol(symbol)
        quantity = validate_quantity(quantity)
        side = side.upper()
        
        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")
            
        display_request_summary("MARKET", symbol, side, quantity)
        client = get_client()
        response = place_market_order(client, symbol, side, quantity)
        
        display_order_summary(response)
        
    except Exception as e:
        console.print(f"[bold red]Failed to place order:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command()
def limit(
    symbol: str = typer.Option(..., prompt=True, help="Trading pair (e.g. BTCUSDT)"),
    side: str = typer.Option(..., prompt=True, help="BUY or SELL"),
    quantity: float = typer.Option(..., prompt=True, help="Order quantity"),
    price: float = typer.Option(..., prompt=True, help="Limit price")
):
    """Place a LIMIT order on Binance Futures Testnet."""
    try:
        symbol = validate_symbol(symbol)
        quantity = validate_quantity(quantity)
        price = validate_price(price)
        side = side.upper()
        
        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")
            
        display_request_summary("LIMIT", symbol, side, quantity, price)
        client = get_client()
        response = place_limit_order(client, symbol, side, quantity, price)
        
        display_order_summary(response)
        
    except Exception as e:
        console.print(f"[bold red]Failed to place order:[/bold red] {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
