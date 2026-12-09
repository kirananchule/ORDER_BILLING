from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

PAYLOAD = {
    "customer_name": "Rahul",
    "coupon_code": "SAVE10",
    "items": [
        {"name": "Keyboard", "price": 1000, "quantity": 2},
        {"name": "Mouse", "price": 500, "quantity": 1},
    ],
}


def test_create_order_total():
    r = client.post("/orders", json=PAYLOAD)
    assert r.status_code == 200
    assert r.json()["total"] == 2655   # fails until the bug is fixed


def test_invalid_coupon():
    r = client.post("/orders", json={**PAYLOAD, "coupon_code": "FAKE"})
    assert r.status_code == 400
