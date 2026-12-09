"""Step 1: calculate subtotal from items."""
from typing import List

from app.core.logger import get_logger
from app.schemas.order import Item

logger = get_logger(__name__)


def calculate_subtotal(items: List[Item]) -> float:
    logger.debug("Items received: %s", items)
    subtotal = 0.0
    for item in items:
        line_total = item.price * item.quantity
        logger.debug("%s: %s x %s = %s", item.name, item.price, item.quantity, line_total)
        subtotal += line_total
    logger.debug("Subtotal = %s", subtotal)
    return subtotal
