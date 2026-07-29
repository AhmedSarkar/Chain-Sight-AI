# Seed Suppliers

# Generates realistic supplier data for Chain Sight AI

import random
from faker import Faker
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.models.supplier import Supplier

fake = Faker()

company_prefix = [
    "Tech",
    "Global",
    "Prime",
    "Future",
    "Next",
    "Smart",
    "Vision",
    "Elite",
    "Digital",
    "Quantum"
]

company_suffix = [
    "Solutions",
    "Technologies",
    "Electronics",
    "Systems",
    "Components",
    "Industries",
    "Supplies",
    "Networks",
    "Logistics",
    "Enterprises"
]

# Supplier Seeder Function

def seed_suppliers(total_supplier = 50):
    db: Session = SessionLocal()

    try:
        for _ in range(50):
            supplier = Supplier(
                name = f"{random.choice(company_prefix)} {random.choice(company_suffix)}",
                email = fake.unique.email(),
                phone = fake.phone_number(),
                city = fake.city(),
                country = fake.country()
            )

            db.add(supplier)
        db.commit()

        print("Successfully inserted 50 suppliers.")
    except Exception as e:
        db.rollback()
        print("Error:",e)

    finally:
        db.close()

if __name__ == "__main__":
    seed_suppliers(50)
