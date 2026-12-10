"""Central place for settings/constants."""
from app.core.logger import get_logger

logger = get_logger(__name__)

TAX_PERCENT = 18

# coupon code -> discount percent
COUPONS = {
    "SAVE10": 10,
    "SAVE20": 20,
}

logger.info("Configuration loaded: TAX_PERCENT=%s, coupons=%s", TAX_PERCENT, sorted(COUPONS))
