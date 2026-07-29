# Analytics API Routes

# Provides business insights and analytics

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.session import get_db

from app.models.supplier import Supplier
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.order import Order
from app.models.shipment import Shipment
from app.models.inventory import Inventory

from app.crud import analytics_crud

router = APIRouter(
    prefix="/analytics",
    tags = ["Analytics"]
)

@router.get("/dashboard")
def dashbord_metrics(
    db: Session = Depends(get_db)
):
    # Returns overall business metrics

    total_suppliers = db.query(Supplier).count()
    total_products = db.query(Product).count()
    total_warehouses = db.query(Warehouse).count()
    total_inventory_records = db.query(Inventory).count()
    total_orders = db.query(Order).count()
    total_shipments = db.query(Shipment).count()

    return{
        "total_suppliers": total_suppliers,
        "total_products": total_products,
        "total_warehouses": total_warehouses,
        "total_inventory_records": total_inventory_records,
        "total_orders": total_orders,
        "total_shipments": total_shipments
    }

@router.get("/low-stock")
def low_stock(
    db: Session = Depends(get_db)
):
    # Products below reorder level.

    data = analytics_crud.get_low_stock_products(db)
    results = []

    for row in data:
        results.append({
            "product_name" : row.product_name,
            "warehouse_name": row.warehouse_name,
            "stock_quantity": row.stock_quantity,
            "reorder_level": row.reorder_level
        })

    return results

@router.get("/inventory-value")
def inventory_value(
    db: Session = Depends(get_db)
):
    # Returns total inventory value.

    total = analytics_crud.get_total_inventory_value(db)

    return{
        "total_inventory_value": total
    }

@router.get("/warehouse-summary")
def warehouse_summary(
    db:Session = Depends(get_db)
):
    #Returns stock summary for every warehouse.

    data = analytics_crud.get_warehouse_summary(db)

    results = []

    for row in data:
        results.append({
            "warehouse_name": row.warehouse_name,
            "total_stock": row.total_stock
        })

    return results

@router.get("/top-products")
def top_products(
    db:Session = Depends(get_db)
):
    #Returns products ranked by quantity ordered.

    data = analytics_crud.get_top_products(db)

    results = []

    for row in data:
        results.append({
            "product_name": row.product_name,

            "total_orders": row.total_orders
        })
    return results

@router.get("/dashbord-summary")
def dahsbord_summary(
    db:Session = Depends(get_db)
):
    # Returns dashboard KPIs

    return analytics_crud.get_dashboard_metrics(db)