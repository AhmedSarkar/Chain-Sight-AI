# Shipment CRUD Operations

# Handles all database operations related to Shipments

from sqlalchemy.orm import Session


from app.models.shipment import Shipment
from app.models.order import Order


from app.schemas.shipment_schema import (
    ShipmentCreate,
    ShipmentUpdate
)

def create_shipment(
    db: Session,
    shipment: ShipmentCreate
):
    """
    Creates a shipment.
    """

    # Check whether the order exists
    order = (
        db.query(Order)
        .filter(Order.id == shipment.order_id)
        .first()
    )

    if order is None:
        return None

    new_shipment = Shipment(

        order_id=shipment.order_id,

        tracking_number=shipment.tracking_number,

        carrier=shipment.carrier
    )

    db.add(new_shipment)

    # Update order status automatically
    order.order_status = "Shipped"

    db.commit()

    db.refresh(new_shipment)

    return new_shipment

def get_all_shipments(
    db: Session
):
    """
    Returns all shipments.
    """

    return db.query(Shipment).all()

def get_shipment_by_id(
    db: Session,
    shipment_id: int
):
    """
    Returns one shipment.
    """

    return (
        db.query(Shipment)
        .filter(Shipment.id == shipment_id)
        .first()
    )

def update_shipment(
    db: Session,
    shipment_id: int,
    shipment_data: ShipmentUpdate
):
    """
    Updates shipment status.
    """

    shipment = get_shipment_by_id(
        db=db,
        shipment_id=shipment_id
    )

    if shipment is None:
        return None

    shipment.shipment_status = shipment_data.shipment_status

    db.commit()

    db.refresh(shipment)

    return shipment

def delete_shipment(
    db: Session,
    shipment_id: int
):
    """
    Deletes a shipment.
    """

    shipment = get_shipment_by_id(
        db=db,
        shipment_id=shipment_id
    )

    if shipment is None:
        return None

    db.delete(shipment)

    db.commit()

    return shipment



