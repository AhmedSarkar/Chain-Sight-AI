# Shipment API Routers

# This file contains all API endpoints related to Shipments

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db

from app.crud import shipment_crud

from app.schemas.shipment_schema import (
    ShipmentCreate,
    ShipmentUpdate,
    ShipmentResponse
)

router = APIRouter(
    prefix="/shipments",
    tags=["Shipments"]
)

@router.post(
    "/",
    response_model=ShipmentResponse,
    status_code=201
)
def create_shipment(
    shipment: ShipmentCreate,
    db: Session = Depends(get_db)
):

    new_shipment = shipment_crud.create_shipment(
        db=db,
        shipment=shipment
    )

    if new_shipment is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    return new_shipment

@router.get(
    "/",
    response_model=list[ShipmentResponse]
)
def get_all_shipments(
    db: Session = Depends(get_db)
):

    return shipment_crud.get_all_shipments(db)

@router.get(
    "/{shipment_id}",
    response_model=ShipmentResponse
)
def get_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):

    shipment = shipment_crud.get_shipment_by_id(
        db=db,
        shipment_id=shipment_id
    )

    if shipment is None:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found."
        )

    return shipment

@router.put(
    "/{shipment_id}",
    response_model=ShipmentResponse
)
def update_shipment(
    shipment_id: int,
    shipment: ShipmentUpdate,
    db: Session = Depends(get_db)
):

    updated_shipment = shipment_crud.update_shipment(
        db=db,
        shipment_id=shipment_id,
        shipment_data=shipment
    )

    if updated_shipment is None:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found."
        )

    return updated_shipment

@router.delete(
    "/{shipment_id}"
)
def delete_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):

    deleted_shipment = shipment_crud.delete_shipment(
        db=db,
        shipment_id=shipment_id
    )

    if deleted_shipment is None:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found."
        )

    return {
        "message": "Shipment deleted successfully."
    }
