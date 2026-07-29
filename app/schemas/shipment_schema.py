# Shipment Schemas

# Pydantic models used for validating Shipment data.

from datetime import datetime

from pydantic import (
    BaseModel,
    Field,
    ConfigDict
)

class ShipmentCreate(BaseModel):
    """
    Schema used while creating a shipment.
    """

    order_id: int

    tracking_number: str = Field(
        ...,
        min_length=5,
        max_length=100
    )

    carrier: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

class ShipmentUpdate(BaseModel):
    """
    Schema used while updating a shipment.
    """

    shipment_status: str

class ShipmentResponse(BaseModel):
    """
    Schema returned to the client.
    """

    id: int

    order_id: int

    tracking_number: str

    carrier: str

    shipment_status: str

    shipment_date: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
