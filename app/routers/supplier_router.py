# Supplier API Routes

#This file contains all API endpoints related to suppliers

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session
from app.database.session import get_db
from app.crud import supplier_crud 
from app.schemas.supplier_schema import (
    SupplierCreate, SupplierResponse, SupplierUpdate
)

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"]
)

@router.post(
    "/",
    response_model=SupplierResponse,
    status_code=201
)
def create_supplier(
    supplier: SupplierCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new supplier.
    """

    return supplier_crud.create_supplier(
        db=db,
        supplier=supplier
    )

@router.get(
    "/",
    response_model=list[SupplierResponse]
)
def get_suppliers(
    db: Session = Depends(get_db)
):
    """
    Retrieve all suppliers.
    """

    return supplier_crud.get_all_suppliers(db)

@router.get(
    "/{supplier_id}",
    response_model=SupplierResponse
)
def get_supplier(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve one supplier.
    """

    supplier = supplier_crud.get_supplier_by_id(
        db,
        supplier_id
    )

    if supplier is None:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    return supplier