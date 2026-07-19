# Warehouse CRUD Operations

# This file contains all database operations related to Warehouse

from sqlalchemy.orm import Session
from app.models.warehouse import Warehouse
from app.schemas.warehouse_schema import(
    WarehouseCreate,
    WarehouseUpdate
)

def create_warehouse(
        db: Session,
        warehouse: WarehouseCreate
): 
    # Creates a new warehouse in the database

    new_warehouse = Warehouse(
        warehouse_name=warehouse.warehouse_name,

        city=warehouse.city,

        state=warehouse.state,

        country=warehouse.country,

        capacity=warehouse.capacity,

        manager_name=warehouse.manager_name
    )

    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)
    return new_warehouse

def get_all_warehouses(
        db: Session
):
    # returns all warehouses.

    return db.query(Warehouse).all()

def get_warehouse_by_id(
        db:Session,
        warehouse_id: int
):
    # Returns one warehouse by its ID.

    return(
        db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    )

def update_warehouse(
        db: Session,
        warehouse_id: int,
        warehouse_data: WarehouseUpdate
):
    # Updates an existing warehouse.

    warehouse = get_warehouse_by_id(
        db = db,
        warehouse_id = warehouse_id
    )

    if warehouse_id is None:
        return None
    
    warehouse.warehouse_name = warehouse_data.warehouse_name

    warehouse.city = warehouse_data.city

    warehouse.state = warehouse_data.state

    warehouse.country = warehouse_data.country

    warehouse.capacity = warehouse_data.capacity

    warehouse.manager_name = warehouse_data.manager_name

    db.commit()

    db.refresh(warehouse)

    return warehouse

def delete_warehouse(
        db: Session,
        warehouse_id: int
):
    # Deletes a warehouse

    warehouse = get_warehouse_by_id(
        db = db,
        warehouse_id= warehouse_id
    )

    if warehouse is None:
        return None
    
    db.delete(warehouse)

    db.commit()

    return warehouse