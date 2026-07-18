# This file imports all the models here

# SQLAlchemy needs to know about every model before creating database tables.

from app.models.user import User
from app.models.supplier import Supplier
from app.models.warehouse import Warehouse
from app.models.product import Product
from app.models.inventory import Inventory
from app.models.order import Order
from app.models.shipment import Shipment
from app.models.forecast import Forecast