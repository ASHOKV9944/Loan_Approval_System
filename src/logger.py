import logging
import sys
from src.config import config

def setup_logger(name: str) -> logging.Logger:
    """Configure application logger"""
    logger = logging.getLogger(name)

    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        logger.setLevel(config.LOG_LEVEL)

    return logger
