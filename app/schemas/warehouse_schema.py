# Warehouse Schemas

# Pydantic models used for validating Warehouse data

from pydantic import BaseModel, Field, ConfigDict

class WarehouseCreate(BaseModel):
    # Schema used while creating a warehouse

    warehouse_name: str = Field(
        ...,
        min_length = 2,
        max_length = 150
    )
    
    city: str = Field(
        ...,
        min_length = 2,
        max_length = 100
    )

    state: str = Field(
        ...,
        min_length= 2,
        max_length= 100
    )

    country: str = Field(
        ...,
        min_length=2,
        max_length= 100
    )

    capacity: int = Field(
        ...,
        gt = 0
    )

    manager_name: str = Field(
        ...,
        min_length= 2,
        max_length= 150
    )

class WarehouseUpdate(BaseModel):
    # Schema used while updating a warehouse

    warehouse_name: str

    city: str

    state: str

    country: str

    capacity: int

    manager_name: str

class WarehouseResponse(BaseModel):
    #Schema returned to the client

    id: int
    warehouse_name: str
    city: str
    state: str
    country: str
    capacity: str
    manager_name: str

    model_config = ConfigDict(
        from_attributes= True
    )