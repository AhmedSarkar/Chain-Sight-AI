# Product CRUD Operations

# This file contains all database operations related to products

from sqlalchemy.orm import Session
from app.models.product import Product

from app.schemas.product_schema import (
    ProductCreate, ProductUpdate
)


def create_product(
        db: Session,
        product: ProductCreate
):
    
    # Creates a new product in the database

    new_product = Product(
        product_name = product.product_name,
        category = product.category,
        price = product.price,
        quantity = product.quantity,
        supplier_id = product.supplier_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

def get_all_products(db: Session):

    #returns all products.

    return db.query(Product).all()


def get_product_by_id(
        db: Session,
        product_id: int
):
    # Returns one product using its ID

    return(
        db.query(Product).filter(Product.id == product_id).first()
    )

def update_product(
        db: Session,
        product_id: int,
        product_data: ProductUpdate
):
    #Updates an existing products

    product = get_product_by_id(db, product_id)

    if product is None:
        return None
    
    product.product_name = product_data.product_name

    product.category = product_data.category

    product.price = product_data.price

    product.quantity = product_data.quantity

    product.supplier_id = product_data.supplier_id

    db.commit()

    db.refresh(product)

    return product

def delete_product(
        db: Session,
        product_id: int
):
    # Deletes a product

    product = get_product_by_id(db, product_id)

    if product is None:
        return None
    
    db.delete(product)
    db.commit()

    return product