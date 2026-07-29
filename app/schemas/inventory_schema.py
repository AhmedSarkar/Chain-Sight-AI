# Inventory Schemas

# Pydantic models used for validating Inventory data

from pydantic import BaseModel, Field, ConfigDict

class InventoryCreate(BaseModel):
    # Schema used while creating a inventory.
    product_id: int
    warehouse_id: int
    stock_quantity: int = Field(
        ...,
        ge = 0
    )
    reorder_level: int = Field(
        ...,
        ge = 0
    )

class InventoryUpdate(BaseModel):
    # Schema used while updating a inventory

   product_id: int
   warehouse_id: int
   stock_quantity: int
   reorder_level: int

class InventoryResponse(BaseModel):
    #Schema returned to the client

    id: int
    product_id: int
    warehouse_id: int
    stock_quantity: int
    reorder_level: int

    model_config = ConfigDict(
        from_attributes= True
    )