"""
Logging utilities for Adaptive Cyber Defense System
"""

import logging
import sys
from pathlib import Path
from datetime import datetime


def setup_logging(
    log_file: str = "logs/acds.log", level: str = "INFO", console: bool = True
):
    """
    Setup logging configuration

    Args:
        log_file: Path to log file
        level: Logging level
        console: Whether to log to console
    """
    # Create logs directory
    Path(log_file).parent.mkdir(parents=True, exist_ok=True)

    # Convert level string to logging level
    log_level = getattr(logging, level.upper(), logging.INFO)

    # Configure logging
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"

    handlers = []

    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(log_level)
    file_handler.setFormatter(logging.Formatter(log_format, date_format))
    handlers.append(file_handler)

    # Console handler
    if console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_handler.setFormatter(logging.Formatter(log_format, date_format))
        handlers.append(console_handler)

    # Configure root logger
    logging.basicConfig(level=log_level, handlers=handlers)

    # Log startup
    logger = logging.getLogger(__name__)
    logger.info(f"Logging initialized at {datetime.now().isoformat()}")


class LoggerAdapter(logging.LoggerAdapter):
    """Custom logger adapter with additional context"""

    def process(self, msg, kwargs):
        return f"[{self.extra.get('component', 'System')}] {msg}", kwargs


def get_logger(name: str, component: str = None):
    """Get logger with component context"""
    logger = logging.getLogger(name)
    if component:
        return LoggerAdapter(logger, {"component": component})
    return logger
