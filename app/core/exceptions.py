"""Custom errors. Services raise these; the router turns them into HTTP responses."""
from app.core.logger import get_logger

logger = get_logger(__name__)


class InvalidCouponError(Exception):
    def __init__(self, code: str):
        logger.info("Starting InvalidCouponError(code=%s)", code)
        self.code = code
        logger.error("Invalid coupon rejected: %s", code)
        super().__init__(f"Invalid coupon: {code}")
