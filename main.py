import fastapi
import pydantic
import uvicorn

from fastapi import FastAPI

from shopping_carts import router as carts_router
from customers import router as customers_router
from invoices import router as invoices_router
from orders import router as orders_router
from payments import router as payments_router
from products import router as products_router



API_PREFIX = "/api/v1"

app = FastAPI(
    title="Webshop API",
    version="1.0.0",
)

app.include_router(customers_router, prefix=API_PREFIX)
app.include_router(products_router, prefix=API_PREFIX)
app.include_router(carts_router, prefix=API_PREFIX)
app.include_router(orders_router, prefix=API_PREFIX)
app.include_router(invoices_router, prefix=API_PREFIX)
app.include_router(payments_router, prefix=API_PREFIX)

@app.get("/", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


