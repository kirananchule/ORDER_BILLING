"""HTTP layer only: receive payload, call service, return response."""
from fastapi import APIRouter, HTTPException

from app.core.exceptions import InvalidCouponError
from app.schemas.order import OrderRequest, OrderResponse
from app.services.order_service import process_order

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderResponse)
def create_order(order: OrderRequest):
    try:
        return process_order(order)
    except InvalidCouponError as e:
        raise HTTPException(status_code=400, detail=str(e))
