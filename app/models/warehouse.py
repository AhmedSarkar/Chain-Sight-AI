# Warehouse model

# Stores warehouse informartion

from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base

class Warehouse(Base):

    __tablename__ = "warehouses"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    warehouse_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    city: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    state: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    country: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    capacity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    manager_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )