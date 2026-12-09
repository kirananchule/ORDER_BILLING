"""Run: pytest -v
test_discount FAILS because of the bug -> a test shows you WHERE it breaks."""
from app.schemas.order import Item
from app.services.discount import calculate_discount
from app.services.pricing import calculate_subtotal
from app.services.tax import calculate_tax


def test_subtotal():
    items = [Item(name="Keyboard", price=1000, quantity=2),
             Item(name="Mouse", price=500, quantity=1)]
    assert calculate_subtotal(items) == 2500


def test_discount():
    assert calculate_discount(2500, "SAVE10") == 250   # fails: gets 25000


def test_tax():
    assert calculate_tax(2250) == 405
