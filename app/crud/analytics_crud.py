# Analytics CRUD

# Business analytics queries

from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.order import Order
from app.models.supplier import Supplier
from app.models.shipment import Shipment

from sqlalchemy import func


# Low_stock_Reports
def get_low_stock_products(
        db: Session
):
    # Returns all products whose stock is below the reorder level.

    result = (
        db.query(
            Product.product_name,
            Warehouse.warehouse_name,
            Inventory.stock_quantity,
            Inventory.reorder_level
        ).join(
            Product,Inventory.product_id == Product.id
        ).join(Warehouse, Inventory.warehouse_id == Warehouse.id).filter(
            Inventory.stock_quantity <= Inventory.reorder_level
        ).all()
    )

    return result

# total Inventory Value
def get_total_inventory_value(
        db: Session
):
    # Returns the total monetary value of all inventory
    total = (
        db.query(
            func.sum(
                Product.price * Inventory.stock_quantity
            )
        ).join(
            Product, Inventory.product_id == Product.id
        ).scalar()
    )

    return total or 0

# Warehouse Summary
def get_warehouse_summary(
        db:Session
):
    # Returns total stock available in each warehouse.

    result = (
        db.query(
            Warehouse.warehouse_name,

            func.sum(
                Inventory.stock_quantity
            ).label("total_stock")
        )
        .join(Inventory, Warehouse.id == Inventory.warehouse_id)
        .group_by(Warehouse.warehouse_name)
        .all()
    )

    return result

#Top-Ordered Products
def get_top_products(
        db:Session
):
    #Returns products ranked by total quantity ordered.

    result = (
        db.query(
            Product.product_name,

            func.sum(
                Order.quantity
            ).label("total_orders")
        )
        .join(
            Order,
            Product.id == Order.product_id
        )
        .group_by(
            Product.product_name
        )
        .order_by(
            func.sum(Order.quantity).desc()
        )
        .all()
    )
    return result

#Dashboard KPIs
def get_dashboard_metrics(
        db: Session
):
    # Returns all important dashboard KPIs

    total_suppliers = db.query(Supplier).count()
    total_products = db.query(Product).count()
    total_warehouses = db.query(Warehouse).count()
    total_inventory = db.query(Inventory).count()
    total_orders = db.query(Order).count()
    total_shipments = db.query(Shipment).count()

    inventory_value = (
        db.query(
            func.sum(
                Product.price * 
                Inventory.stock_quantity
            )
        )
        .join(
            Product,
            Inventory.product_id == Product.id
        )
        .scalar()
        or 0
    )

    low_stock = (
        db.query(Inventory)
        .filter(
            Inventory.stock_quantity <= Inventory.reorder_level
        )
         .count()
    )

    return {
        "total_suppliers": total_suppliers,
        "total_products": total_products,
        "total_warehouses": total_warehouses,
        "total_inventory_records": total_inventory,
        "total_orders": total_orders,
        "total_shipments": total_shipments,
        "inventory_value": inventory_value,
        "low_stock_products": low_stock
    }