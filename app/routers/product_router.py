# Product API Routes

# This file contains all API endpoints related to Products

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.crud import product_crud
from app.schemas.product_schema import(
    ProductCreate,
    ProductResponse,
    ProductUpdate
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.post(
    "/",
    response_model= ProductResponse,
    status_code= 201
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    # Create a new product

    return product_crud.create_product(
        db = db,
        product=product
    )

@router.get(
    "/",
    response_model=list[ProductResponse]
)

def get_all_products(
    db: Session = Depends(get_db)
):
    # Retrieve all products

    return product_crud.get_all_products(db)

@router.get(
    "/{product_id}",
    response_model= ProductResponse
)

def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    # Retrieve one product

    product = product_crud.get_product_by_id(
        db = db,
        product_id= product_id
    )

    if product_id is None:
        raise HTTPException(
            status_code= 404,
            detail = "Product not found."
        )
    return product

@router.put(
    "/{product_id}",
    response_model= ProductResponse
)

def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    # Update an existing product

    updated_product = product_crud.update_product(
        db = db,
        product_id= product_id,
        product_data= product
    )

    if update_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found."
        )
    return updated_product

@router.delete(
    "/{product_id}"
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    # Delete a product

    deleted_product = product_crud.delete_product(
        db = db,
        product_id= product_id
    )

    if deleted_product is None:
        raise HTTPException(
            status_code= 404,
            detail = "Product not found."
        )
    return {
        "message" : "Product deleted successfully."
    }