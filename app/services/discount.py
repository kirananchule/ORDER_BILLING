"""Step 2: coupon -> discount amount."""
from typing import Optional

from app.core.config import COUPONS
from app.core.exceptions import InvalidCouponError
from app.core.logger import get_logger

logger = get_logger(__name__)


def get_discount_percent(coupon_code: Optional[str]) -> int:
    if not coupon_code:
        return 0
    percent = COUPONS.get(coupon_code)
    logger.debug("Coupon=%s -> percent=%s", coupon_code, percent)
    if percent is None:
        raise InvalidCouponError(coupon_code)
    return percent


def calculate_discount(subtotal: float, coupon_code: Optional[str]) -> float:
    """Returns the discount AMOUNT (not percent)."""
    percent = get_discount_percent(coupon_code)
    discount = subtotal * percent  # <-- BUG: percent should be divided by 100
    logger.debug("Discount amount = %s", discount)
    return discount
