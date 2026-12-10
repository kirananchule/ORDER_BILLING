"""HTTP layer only: receive payload, call service, return response."""
from fastapi import APIRouter, HTTPException

from app.core.exceptions import InvalidCouponError
from app.core.logger import get_logger
from app.schemas.order import OrderRequest, OrderResponse
from app.services.order_service import process_order

logger = get_logger(__name__)
router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderResponse)
def create_order(order: OrderRequest):
    logger.info("Starting create_order")
    try:
        response = process_order(order)
        logger.info("POST /orders completed")
        return response
    except InvalidCouponError as e:
        logger.warning("Invalid coupon '%s' for customer=%s", e.code, order.customer_name)
        raise HTTPException(status_code=400, detail=str(e))
