# Order Schemas

# Pydantic models used for validating Order data.

from datetime import datetime

from pydantic import (
    BaseModel,
    Field,
    ConfigDict
)

class OrderCreate(BaseModel):
    """
    Schema used while creating an order.
    """

    product_id: int

    warehouse_id: int

    quantity: int = Field(
        ...,
        gt=0
    )

class OrderUpdate(BaseModel):
    """
    Schema used while updating an order.
    """

    quantity: int = Field(
        ...,
        gt=0
    )

    order_status: str

class OrderResponse(BaseModel):
    """
    Schema returned to the client.
    """

    id: int

    product_id: int

    warehouse_id: int

    quantity: int

    order_status: str

    order_date: datetime

    model_config = ConfigDict(
        from_attributes=True
    )

