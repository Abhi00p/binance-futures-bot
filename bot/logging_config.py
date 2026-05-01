import logging
from logging.handlers import RotatingFileHandler
from rich.logging import RichHandler

def setup_logger():
    # Setup the logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Disable propagating to root logger to avoid duplicate prints
    logger.propagate = False

    # Check if handlers already exist to avoid adding multiples
    if not logger.handlers:
        # File handler (logs everything including DEBUG)
        file_handler = RotatingFileHandler(
            "trading_bot.log", maxBytes=5*1024*1024, backupCount=2
        )
        file_handler.setLevel(logging.DEBUG)
        file_format = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        file_handler.setFormatter(file_format)
        
        # Console handler using Rich (logs INFO and above for CLI UX)
        console_handler = RichHandler(rich_tracebacks=True, markup=True)
        console_handler.setLevel(logging.INFO)
        console_format = logging.Formatter("%(message)s")
        console_handler.setFormatter(console_format)
        
        # Add handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger

logger = setup_logger()
