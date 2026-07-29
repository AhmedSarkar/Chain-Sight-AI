"""
=========================================================
Seed Orders

Generates realistic customer orders
for Chain Sight AI.
=========================================================
"""

# ==========================================================
# Imports
# ==========================================================

import random

from faker import Faker
from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.models.order import Order
from app.models.inventory import Inventory

# ==========================================================
# Faker
# ==========================================================

fake = Faker()

# ==========================================================
# Order Seeder Function
# ==========================================================

def seed_orders(total_orders: int = 20000):

    db: Session = SessionLocal()

    try:

        # Get all inventory records
        inventory_items = db.query(Inventory).all()

        # Check if inventory exists
        if not inventory_items:

            print("❌ No inventory found.")
            return

        # Order statuses
        order_statuses = [
            "Pending",
            "Processing",
            "Shipped",
            "Delivered",
            "Cancelled"
        ]

        # Generate orders
        for _ in range(total_orders):

            inventory = random.choice(inventory_items)

            order = Order(

                product_id=inventory.product_id,

                warehouse_id=inventory.warehouse_id,

                quantity=random.randint(
                    1,
                    min(10, inventory.stock_quantity)
                ),

                order_status=random.choice(order_statuses),

                order_date=fake.date_time_between(
                    start_date="-2y",
                    end_date="now"
                )

            )

            db.add(order)

        db.commit()

        order_count = db.query(Order).count()

        print(f"✅ {total_orders} orders inserted successfully.")
        print(f"📦 Total orders in database: {order_count}")

    except Exception as e:

        db.rollback()

        print("❌ Error:", e)

    finally:

        db.close()


# ==========================================================
# Run Seeder
# ==========================================================

if __name__ == "__main__":

    seed_orders(20000)