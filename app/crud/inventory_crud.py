# Inventory CRUD Operations

# This file contains all database operations related to Inventory

from sqlalchemy.orm import Session
from app.models.inventory import Inventory
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.schemas.inventory_schema import(
    InventoryCreate,
    InventoryUpdate
)

def create_inventory(
        db: Session,
        inventory: InventoryCreate
): 
    # Creates a new inventory in the database

    #Check whether the product exists
    product = (
        db.query(Product).filter(Product.id == inventory.product_id).first()
    )

    if product is None:
        return None
    
    #Check whether the warehouse exists
    warehouse = (
        db.query(Warehouse).filter(Warehouse.id == inventory.warehouse_id).first()
    )

    if warehouse is None:
        return None
    
    new_inventory = Inventory(
         product_id=inventory.product_id,

        warehouse_id=inventory.warehouse_id,

        stock_quantity=inventory.stock_quantity,

        reorder_level=inventory.reorder_level
    )
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    
def get_all_inventory(
        db: Session
):
    # returns all inventory records.

    return db.query(Inventory).all()

def get_inventory_by_id(
        db:Session,
        inventory_id: int
):
    # Returns one inventory by its ID.

    return(
        db.query(Inventory).filter(Inventory.id == inventory_id).first()
    )

def update_inventory(
        db: Session,
        inventory_id: int,
        inventory_data: InventoryUpdate
):
    # Updates an inventory record.

    inventory = get_inventory_by_id(
        db=db,
        inventory_id=inventory_id
    )

    if inventory is None:
        return None

    inventory.product_id = inventory_data.product_id

    inventory.warehouse_id = inventory_data.warehouse_id

    inventory.stock_quantity = inventory_data.stock_quantity

    inventory.reorder_level = inventory_data.reorder_level

    db.commit()

    db.refresh(inventory)

    return inventory

def delete_inventory(
    db: Session,
    inventory_id: int
):
    """
    Deletes an inventory record.
    """

    inventory = get_inventory_by_id(
        db=db,
        inventory_id=inventory_id
    )

    if inventory is None:
        return None

    db.delete(inventory)

    db.commit()

    return inventory