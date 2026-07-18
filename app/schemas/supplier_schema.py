# Supplier Schema

from pydantic import BaseModel, EmailStr

class SupplierCreate(BaseModel):

    name: str
    email: EmailStr
    phone: str
    city: str
    country: str

class SupplierResponse(SupplierCreate):

    id: int

    class Config:
        from_attributes = True

class SupplierUpdate(BaseModel):

    # Schema used when updating a supplier

    name: str
    email: EmailStr
    phone: str
    city: str
    country: str