# Product Schema

# Pydantic models used for API request and response

from pydantic import BaseModel, Field
from pydantic import ConfigDict

class ProductCreate(BaseModel):

    # Schema used when creating a new product.

    product_name: str = Field(
        ...,
        min_length = 2,
        max_length = 150
    )

    category: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    price: float = Field(
        ...,
        gt = 0
    )
    quantity: int = Field(
        ...,
        ge = 0
    )

    supplier_id: int

class ProductUpdate(BaseModel):
    # Schema used when updating a product
    product_name: str
    category: str
    price: float
    quantity: int
    supplier_id: int

class ProductResponse(BaseModel):
    #Schema returned to the client

    id: int
    product_name: str
    category: str
    price: float
    supplier_id: int

    model_config = ConfigDict(
        from_attributes=True
    )