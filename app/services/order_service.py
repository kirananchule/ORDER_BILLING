"""Orchestrator: calls the small services in order.
This is the best file to put a breakpoint in."""
from app.core.logger import get_logger
from app.schemas.order import OrderRequest, OrderResponse
from app.services.discount import calculate_discount
from app.services.pricing import calculate_subtotal
from app.services.tax import calculate_tax

logger = get_logger(__name__)


def process_order(order: OrderRequest) -> OrderResponse:
    logger.info("Processing order for %s", order.customer_name)

    subtotal = calculate_subtotal(order.items)
    discount = calculate_discount(subtotal, order.coupon_code)
    after_discount = subtotal - discount

    # breakpoint()   # <- uncomment to pause here and inspect variables

    tax = calculate_tax(after_discount)
    total = after_discount + tax

    response = OrderResponse(
        customer=order.customer_name,
        subtotal=subtotal,
        discount=discount,
        tax=tax,
        total=total,
    )
    logger.info("Result: %s", response)
    return response
