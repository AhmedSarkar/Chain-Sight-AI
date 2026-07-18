# Warehouse model

# Stores warehouse informartion

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base

class Warehouse(Base):

    __tablename__ = "warehouse"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    warehouse_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    city: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    state: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    capacity: Mapped[int] = mapped_column(
        nullable=False
    )