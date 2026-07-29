# Inventory Model

# Tracks stock available in each warehouse

from sqlalchemy import Integer, ForeignKey

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

class Inventory(Base):

    __tablename__ = "inventory"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id")
    )

    stock_quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    reorder_level: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    product = relationship("Product")
    warehouse = relationship("Warehouse")