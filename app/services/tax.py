"""Step 3: tax on the discounted amount."""
from app.core.config import TAX_PERCENT
from app.core.logger import get_logger

logger = get_logger(__name__)


def calculate_tax(amount: float) -> float:
    logger.info("Starting calculate_tax(amount=%s)", amount)
    tax = amount * TAX_PERCENT / 100
    logger.debug("Tax on %s = %s", amount, tax)
    return tax
