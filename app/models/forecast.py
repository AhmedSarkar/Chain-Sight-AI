# Forecast Model

# Stores machine learning demand predictions

from sqlalchemy import Float, DateTime, ForeignKey, func

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

class Forecast(Base):

    __tablename__ = "forecasts"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

   
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

   
    predicted_demand: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

   
    model_accuracy: Mapped[float] = mapped_column(
        Float
    )

    
    prediction_date: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    
    product = relationship("Product")