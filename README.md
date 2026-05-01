# Binance Futures Testnet Trading Bot

A Python application that places orders on the Binance Futures Testnet (USDT-M) using direct REST calls (`requests`). 

It provides a clean, reusable structure with proper logging, error handling, and a modern CLI experience using `Typer` and `Rich`.

## Features
- **Orders**: Place MARKET and LIMIT orders.
- **Enhanced CLI UX (Bonus)**: Interactive prompts for missing inputs, validated input, and beautiful table-based order summaries.
- **Logging**: Comprehensive logging to `trading_bot.log` (request/response payloads, debugging info) and user-friendly console output.
- **Direct REST calls**: Uses `requests` with custom HMAC SHA256 signing, demonstrating clean API wrapper design without relying on thick third-party libraries.

## Project Structure
```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py        # Binance client wrapper (REST & HMAC auth)
│   ├── orders.py        # Order placement logic
│   ├── validators.py    # Input validation
│   └── logging_config.py # Log configuration
├── cli.py               # Typer CLI entry point
├── requirements.txt     
├── .env.example         # Template for API keys
└── README.md
```

## Setup

1. **Clone/extract the repository.**
2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure API Keys:**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and add your Binance Futures Testnet API Key and Secret.

## How to Run Examples

The CLI provides two main commands: `market` and `limit`. You can pass arguments directly, or if omitted, the CLI will interactively prompt you for them.

### View Help
```bash
python cli.py --help
python cli.py market --help
python cli.py limit --help
```

### Place a Market Order
```bash
# Direct arguments
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.005

# Or run interactively (it will prompt for inputs)
python cli.py market
```

### Place a Limit Order
```bash
python cli.py limit --symbol BTCUSDT --side SELL --quantity 0.01 --price 65000.50
```

## Assumptions
- Only USDT-M futures pairs are supported (e.g. `BTCUSDT`).
- API requests default to "GTC" (Good Till Cancel) for timeInForce on LIMIT orders.
- Python 3.7+ is required.

## Logging
Check the `trading_bot.log` file in the project root directory for detailed logs of your API interactions, which are particularly useful for debugging network issues or API validation errors.
