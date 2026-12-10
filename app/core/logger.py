"""Logging setup. Every file uses get_logger(__name__) so the log line
shows exactly which module/function printed it."""
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)-5s | %(name)s.%(funcName)s | %(message)s",
)


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.debug("Logger created for %s", name)
    return logger
