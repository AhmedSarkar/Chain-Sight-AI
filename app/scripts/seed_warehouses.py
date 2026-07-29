# Seed Warehouses

# Generates realistic warehouse data for chain sight AI

import random

from faker import Faker
from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.models.warehouse import Warehouse

fake = Faker()

warehouse_prefix = [
    "North",
    "South",
    "East",
    "West",
    "Central",
    "Global",
    "Prime",
    "Metro",
    "Regional",
    "National"
]

warehouse_suffix = [
    "Distribution Center",
    "Warehouse",
    "Storage Hub",
    "Logistics Center",
    "Supply Hub",
    "Distribution Hub",
    "Fulfillment Center",
    "Storage Facility"
]

def seed_warehouses(total_warehouse = 20):
    db: Session = SessionLocal()

    try:
        for _ in range(total_warehouse):
            warehouse = Warehouse(
                warehouse_name=f"{random.choice(warehouse_prefix)} {random.choice(warehouse_suffix)}",
                city = fake.city(),
                state = fake.state(),
                country = fake.country(),
                capacity = random.randint(5000,25000),
                manager_name = fake.name()
            )
            db.add(warehouse)
        db.commit()

        print(f"{total_warehouse} warehouses inserted successfully")

    except Exception as e:
        db.rollback()
        print("Error:", e)
    finally:
        db.close()

if __name__ == "__main__":
    seed_warehouses()