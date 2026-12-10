from pathlib import Path
import sys

# When this file is run directly, Python searches app/ rather than the project root.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fastapi import FastAPI

from app.core.logger import get_logger
from app.routers import orders

logger = get_logger(__name__)

app = FastAPI(title="Order Billing - Debug Demo")
app.include_router(orders.router)
logger.info("FastAPI application created; router registered")


@app.get("/health")
def health():
    logger.info("Starting health()")
    logger.info("Health check requested")
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    logger.info("Starting Uvicorn on port 8000")
    uvicorn.run("app.main:app", port=8000)