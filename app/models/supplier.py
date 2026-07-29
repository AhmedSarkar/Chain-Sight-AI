# Supplier Model

# Stores information about companies supplying products

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from typing import List
from app.database.base import Base

class Supplier(Base):

    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable = False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    phone: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    city: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    
    country: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )