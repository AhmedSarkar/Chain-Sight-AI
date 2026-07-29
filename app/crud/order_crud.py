# Order CRUD Operations

# Handles all database operarions related to Orders

from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.inventory import Inventory

from app.schemas.order_schema import (
    OrderCreate,
    OrderUpdate
)

def create_order(
    db: Session,
    order: OrderCreate
):
    """
    Creates a new order.

    Before creating an order:
    1. Check whether the product exists.
    2. Check whether the warehouse exists.
    3. Check inventory.
    4. Check available stock.
    5. Reduce stock.
    6. Save the order.
    """

    product = (
        db.query(Product)
        .filter(Product.id == order.product_id)
        .first()
    )

    if product is None:
        return None


    warehouse = (
        db.query(Warehouse)
        .filter(Warehouse.id == order.warehouse_id)
        .first()
    )

    if warehouse is None:
        return None

    inventory = (
        db.query(Inventory)
        .filter(
            Inventory.product_id == order.product_id,
            Inventory.warehouse_id == order.warehouse_id
        )
        .first()
    )

    if inventory is None:
        return None

    if inventory.stock_quantity < order.quantity:
        return None

    inventory.stock_quantity -= order.quantity


    new_order = Order(

        product_id=order.product_id,

        warehouse_id=order.warehouse_id,

        quantity=order.quantity
    )

    db.add(new_order)

    db.commit()

    db.refresh(new_order)

    return new_order

def get_all_orders(
    db: Session
):
    """
    Returns all orders.
    """

    return db.query(Order).all()

def get_order_by_id(
    db: Session,
    order_id: int
):
    """
    Returns one order.
    """

    return (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )

def update_order(
    db: Session,
    order_id: int,
    order_data: OrderUpdate
):
    """
    Updates an order.
    """

    order = get_order_by_id(
        db,
        order_id
    )

    if order is None:
        return None

    order.quantity = order_data.quantity

    order.order_status = order_data.order_status

    db.commit()

    db.refresh(order)

    return order

def delete_order(
    db: Session,
    order_id: int
):
    """
    Deletes an order.
    """

    order = get_order_by_id(
        db,
        order_id
    )

    if order is None:
        return None

    db.delete(order)

    db.commit()

    return order