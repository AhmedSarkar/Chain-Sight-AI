# Shipment Model

# tracks shipments for customer orders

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

   
    shipment_status: Mapped[str] = mapped_column(
        String(50),
        default="Preparing"
    )

    
    courier_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    
    tracking_number: Mapped[str] = mapped_column(
        String(100),
        unique=True
    )

    dispatched_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    order = relationship("Order")
