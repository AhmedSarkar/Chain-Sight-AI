from fastapi import FastAPI

from app.database.database import engine
from app.database.base import Base

from app.config.settings import Settings

#Models
from app.models.user import User
from app.models.supplier import Supplier
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.inventory import Inventory
from app.models.order import Order
from app.models.shipment import Shipment
from app.models.forecast import Forecast


#Routers
from app.routers import supplier_router
from app.routers import product_router
from app.routers import warehouse_router
from app.routers import inventory_router
from app.routers import order_router
from app.routers import shipment_router
from app.routers import prediction_router
from app.routers import analytics_router


Base.metadata.create_all(bind=engine)
app = FastAPI(
    title = Settings.APP_NAME,
    description= "AI-powered Supply Chain Analytics Platform",
    version= Settings.APP_VERSION,
)

app.include_router(
    supplier_router.router
)

app.include_router(
    product_router.router
)

app.include_router(
    warehouse_router.router
)

app.include_router(
    inventory_router.router
)

app.include_router(
    order_router.router
)

app.include_router(
    shipment_router.router
)

app.include_router(
    analytics_router.router
)

app.include_router(
    prediction_router.router
)

@app.get("/")
def root():
    return {
        "message": f"Welcome to {Settings.APP_NAME} 📊🚀",
        "version": Settings.APP_VERSION,
        "database": Settings.DATABASE_NAME,
        "status": "Backend is running successfully."
    }