from pydantic import BaseModel


class PredictionRequest(BaseModel):

    product_id: int
    warehouse_id: int
    order_status: str
    stock_quantity: int
    reorder_level: int
    category: int
    price: float
    city: str
    country: str
    carrier: int
    shipment_status: int
    order_year: int
    order_month: int
    order_day: int
    order_dayofweek: int
    delivery_days: int
    low_stock: int