# Shipment Model

# tracks shipments for customer orders

from datetime import datetime
from sqlalchemy import String, DateTime, ForeignKey, func

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

class Shipment(Base):
    __tablename__ = "shipments"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

   
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"),
        nullable=False
    )

    tracking_number: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )
    carrier: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )


    shipment_status: Mapped[str] = mapped_column(
        String(150),
        default="Pending",
        nullable=False
    )


    shipment_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


    order = relationship("Order")
