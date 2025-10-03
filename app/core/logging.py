from loguru import logger
import sys
from typing import Optional


def configure_logging(level: str = "INFO", json: bool = False) -> None:
    logger.remove()
    sink: object = sys.stdout
    if json:
        logger.add(sink, level=level, serialize=True)
    else:
        logger.add(sink, level=level, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>")


def get_logger(name: Optional[str] = None):
    return logger if name is None else logger.bind(name=name)
