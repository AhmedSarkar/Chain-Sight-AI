# Supplier CRUD Operations

# This file contains all database operations related to suppliers

from sqlalchemy.orm import Session

from app.models.supplier import Supplier

from app.schemas.supplier_schema import SupplierCreate, SupplierUpdate


def create_supplier(db: Session, supplier: SupplierCreate):
    """
    Create a new supplier in the database.

    Parameters
    ----------
    db : Session
        Active database session.

    supplier : SupplierCreate
        Data received from the API.

    Returns
    -------
    Supplier
        Newly created supplier object.
    """

    new_supplier = Supplier(
        name=supplier.name,
        email = supplier.email,
        phone = supplier.phone,
        city = supplier.city,
        country = supplier.country
    )

    db.add(new_supplier)

    db.commit()

    db.refresh(new_supplier)

    return new_supplier

def get_all_suppliers(db: Session):
    """
    Retrieve all suppliers from the database.
    """

    suppliers = db.query(Supplier).all()

    return suppliers

def get_supplier_by_id(db: Session, supplier_id: int):
    """
    Retrieve a supplier by its ID.
    """

    supplier = (
        db.query(Supplier)
        .filter(Supplier.id == supplier_id)
        .first()
    )

    return supplier

def update_supplier(
        db: Session,
        supplier_id: int,
        supplier_data: SupplierUpdate
):
    # Update an existing supplier

    supplier = (
        db.query(Supplier).filter(Supplier.id == supplier_id).first()
    )

    if supplier is None:
        return None
    
    supplier.name == supplier_data.name
    supplier.email = supplier_data.email
    supplier.phone = supplier_data.phone
    supplier.city = supplier_data.city
    supplier.country = supplier_data.country

    db.commit()
    db.refresh(supplier)
    return supplier


def delete_supplier(db: Session, supplier_id: int):
    """
    Delete a supplier by ID.
    """

    supplier = (
        db.query(Supplier)
        .filter(Supplier.id == supplier_id)
        .first()
    )

    if supplier is None:
        return None

    db.delete(supplier)

    db.commit()

    return supplier