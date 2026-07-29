"""
=========================================================
Seed Shipments

Creates shipment records for orders.
=========================================================
"""

import random

from faker import Faker
from sqlalchemy.orm import Session

from app.database.session import SessionLocal

from app.models.shipment import Shipment
from app.models.order import Order

fake = Faker()

shipping_companies = [
    "FedEx",
    "DHL",
    "UPS",
    "Blue Dart",
    "Delhivery",
    "DTDC"
]

shipment_statuses = [
    "Preparing",
    "Packed",
    "In Transit",
    "Out for Delivery",
    "Delivered",
    "Delayed"
]


def seed_shipments():

    db: Session = SessionLocal()

    try:

        orders = db.query(Order).filter(
            Order.order_status != "Cancelled"
        ).all()

        if not orders:

            print("❌ No valid orders found.")
            return

        for order in orders:

            shipment = Shipment(

                order_id=order.id,

                tracking_number=fake.uuid4(),

                carrier=random.choice(
                    shipping_companies
                ),

                shipment_status=random.choice(
                    shipment_statuses
                ),

                shipment_date=fake.date_time_between(
                    start_date=order.order_date,
                    end_date="now"
                )

            )

            db.add(shipment)

        db.commit()

        shipment_count = db.query(Shipment).count()

        print("✅ Shipments inserted successfully.")
        print(f"🚚 Total Shipments: {shipment_count}")

    except Exception as e:

        db.rollback()

        print("❌ Error:", e)

    finally:

        db.close()


if __name__ == "__main__":

    seed_shipments()