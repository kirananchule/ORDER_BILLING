from fastapi import FastAPI

from app.routers import orders

app = FastAPI(title="Order Billing - Debug Demo")
app.include_router(orders.router)


@app.get("/health")
def health():
    return {"status": "ok"}
