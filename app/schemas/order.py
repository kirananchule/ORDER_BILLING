"""Payload structure (request) and response structure."""
from typing import List, Optional

from pydantic import BaseModel, Field

from app.core.logger import get_logger

logger = get_logger(__name__)


class Item(BaseModel):
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(gt=0)


class OrderRequest(BaseModel):
    customer_name: str
    coupon_code: Optional[str] = None
    items: List[Item]



class OrderResponse(BaseModel):
    customer: str
    subtotal: float
    discount: float
    tax: float
    total: float

   