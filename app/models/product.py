# Product Model

# Stores product information

from sqlalchemy import String, Float, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class Product(Base):

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    product_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )


    price: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

  
    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    
    supplier_id: Mapped[int] = mapped_column(
        ForeignKey("suppliers.id"),
        nullable=False
    )

   
    supplier = relationship("Supplier")
