# Order Billing - FastAPI Debugging Demo

## Structure
```
order_billing/
├── app/
│   ├── main.py                 # app entry point
│   ├── routers/orders.py       # HTTP layer (endpoint)
│   ├── schemas/order.py        # payload / response models
│   ├── services/
│   │   ├── order_service.py    # orchestrator (calls the steps)
│   │   ├── pricing.py          # step 1: subtotal
│   │   ├── discount.py         # step 2: discount   <-- BUG here
│   │   └── tax.py              # step 3: tax
│   └── core/
│       ├── config.py           # constants (tax %, coupons)
│       ├── logger.py           # logging setup
│       └── exceptions.py       # custom errors
├── tests/                      # pytest
├── sample_payload.json
└── requirements.txt
```

## Flow
payload -> router -> order_service -> pricing -> discount -> tax -> response

## Run
```
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Swagger UI: http://127.0.0.1:8000/docs

## Test
```
pytest -v
```
Expected total = 2655. The bug makes tests fail. Find and fix it.
