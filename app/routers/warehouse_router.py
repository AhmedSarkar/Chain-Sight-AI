# Warehouse API Routes

# this file contains all API endpoints related to Warehouse

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.crud import warehouse_crud
from app.schemas.warehouse_schema import(
    WarehouseCreate,
    WarehouseResponse,
    WarehouseUpdate
)

router = APIRouter(
    prefix= "/warehouses",
    tags=["Warehouses"]
)

@router.post(
    "/",
    response_model= WarehouseResponse,
    status_code=201
)

def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db)
):
    # Create a new warehouse

    return warehouse_crud.create_warehouse(
        db = db,
        warehouse= warehouse
    )

@router.get(
    "/",
    response_model=list[WarehouseResponse]
)

def get_all_warehouses(
    db: Session = Depends(get_db)
):
    # Retrieve all warehouses.

    return warehouse_crud.get_all_warehouses(db)

@router.get(
    "/{warehouse_id}",
    response_model= WarehouseResponse
)

def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    # Retrieve one warehouse

    warehouse = warehouse_crud.get_warehouse_by_id(
        db = db,
        warehouse_id= warehouse_id
    )

    if warehouse is None:
        raise HTTPException(
            status_code= 404,
            detail= "Warehouse not found."
        )
    return warehouse

@router.put(
    "/{warehouse_id}",
    response_model= WarehouseResponse
)

def update_warehouse(
    warehouse_id: int,
    warehouse: WarehouseUpdate,
    db: Session = Depends(get_db)
):
    # Update an existing warehouse

    updated_warehouse = warehouse_crud.update_warehouse(
        db = db,
        warehouse_id= warehouse_id,
        warehouse_data= warehouse
    )

    if updated_warehouse is None:
        raise HTTPException(
            status_code= 404,
            detail = "Warehouse not found."
        )
    return updated_warehouse

@router.delete(
    "/{warehouse_id}"
)

def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    # Delete a warehouse.

    deleted_warehouse = warehouse_crud.delete_warehouse(
        db = db,
        warehouse_id= warehouse_id
    )

    if deleted_warehouse is None:
        raise HTTPException(
            status_code= 404,
            detail= "Warehouse not found."
        )
    return {
        "message" : "Warehouse deleted successfully."
    }
