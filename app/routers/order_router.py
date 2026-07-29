# Order API Routes

# This file contains all API endpoints related to Orders

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.crud import order_crud
from app.schemas.order_schema import (
    OrderCreate,
    OrderUpdate,
    OrderResponse
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post(
    "/",
    response_model=OrderResponse,
    status_code=201
)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new order.
    """

    new_order = order_crud.create_order(
        db=db,
        order=order
    )

    if new_order is None:
        raise HTTPException(
            status_code=400,
            detail="Unable to create order. Check Product, Warehouse, Inventory, or Stock."
        )

    return new_order

@router.get(
    "/",
    response_model=list[OrderResponse]
)
def get_all_orders(
    db: Session = Depends(get_db)
):
    """
    Retrieve all orders.
    """

    return order_crud.get_all_orders(db)

@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve one order.
    """

    order = order_crud.get_order_by_id(
        db=db,
        order_id=order_id
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    return order

@router.put(
    "/{order_id}",
    response_model=OrderResponse
)
def update_order(
    order_id: int,
    order: OrderUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an order.
    """

    updated_order = order_crud.update_order(
        db=db,
        order_id=order_id,
        order_data=order
    )

    if updated_order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    return updated_order

@router.delete(
    "/{order_id}"
)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an order.
    """

    deleted_order = order_crud.delete_order(
        db=db,
        order_id=order_id
    )

    if deleted_order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    return {
        "message": "Order deleted successfully."
    }