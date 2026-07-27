import logging
from pathlib import Path

from telegram_vault_transfer.config import get_settings

PACKAGE_NAME = "telegram_vault_transfer"


def _build_console_handler(formatter: logging.Formatter) -> logging.Handler:
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    return handler


def _build_file_handler(formatter: logging.Formatter) -> logging.Handler:
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)

    handler = logging.FileHandler(logs_dir / "app.log")
    handler.setFormatter(formatter)
    return handler


def configure_logging() -> None:

    settings = get_settings()
    logger = logging.getLogger(PACKAGE_NAME)
    logger.setLevel(settings.log_level)

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        logger.addHandler(_build_console_handler(formatter))
        logger.addHandler(_build_file_handler(formatter))


def get_logger(moudle_name: str) -> logging.Logger:
    return logging.getLogger(moudle_name)
