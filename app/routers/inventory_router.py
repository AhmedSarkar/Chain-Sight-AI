# Inventory API Routes

# this file contains all API endpoints related to Inventory

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.crud import inventory_crud

from app.schemas.inventory_schema import(
    InventoryCreate,
    InventoryResponse,
    InventoryUpdate
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)

@router.post(
    "/",
    response_model=InventoryResponse,
    status_code=201
)
def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new inventory record.
    """

    new_inventory = inventory_crud.create_inventory(
        db=db,
        inventory=inventory
    )

    if new_inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Product or Warehouse not found."
        )

    return new_inventory

@router.get(
    "/",
    response_model=list[InventoryResponse]
)
def get_all_inventory(
    db: Session = Depends(get_db)
):
    """
    Retrieve all inventory records.
    """

    return inventory_crud.get_all_inventory(db)

@router.get(
    "/{inventory_id}",
    response_model=InventoryResponse
)
def get_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve one inventory record.
    """

    inventory = inventory_crud.get_inventory_by_id(
        db=db,
        inventory_id=inventory_id
    )

    if inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory record not found."
        )

    return inventory

@router.put(
    "/{inventory_id}",
    response_model=InventoryResponse
)
def update_inventory(
    inventory_id: int,
    inventory: InventoryUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an inventory record.
    """

    updated_inventory = inventory_crud.update_inventory(
        db=db,
        inventory_id=inventory_id,
        inventory_data=inventory
    )

    if updated_inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory record not found."
        )

    return updated_inventory

@router.delete(
    "/{inventory_id}"
)
def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an inventory record.
    """

    deleted_inventory = inventory_crud.delete_inventory(
        db=db,
        inventory_id=inventory_id
    )

    if deleted_inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory record not found."
        )

    return {
        "message": "Inventory deleted successfully."
    }