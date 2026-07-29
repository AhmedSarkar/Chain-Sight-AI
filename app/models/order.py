# Order Model

# Stores customer orders

# One order represents a purchase request for a specific product

from sqlalchemy import String, Integer, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class Order(Base):

    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        nullable=False
    )

    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id"),
        nullable=False
    )

   
    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

   
    order_status: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        default="Pending"
    )

    
    order_date: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

   
    product = relationship("Product")
    warehouse = relationship("Warehouse")
