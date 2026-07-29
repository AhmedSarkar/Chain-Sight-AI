# Seed Products

# Generates realistic product data for chain sight AI

import random

from faker import Faker
from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.models.product import Product
from app.models.supplier import Supplier

fake = Faker()

products = {
    "Laptop": [
        "Dell Latitude 7440",
        "HP EliteBook 840",
        "Lenovo ThinkPad X1",
        "Apple MacBook Pro",
        "Asus ZenBook 14"
    ],

    "Monitor": [
        "Dell UltraSharp 27",
        "LG UltraWide 34",
        "Samsung Odyssey G5",
        "Acer Nitro 24",
        "BenQ PD2705"
    ], 

    "Keyboard":[
        "Logitech MX Keys",
        "Keychron K8",
        "Razer BlackWidow",
        "Dell KB216",
        "HP Wireless Keyboard"
    ],

    "Mouse": [
         "Logitech MX Master 3S",
        "Razer DeathAdder",
        "HP Wireless Mouse",
        "Dell MS116",
        "Lenovo Legion M300"
    ],

    "SSD": [
        "Samsung 970 EVO Plus",
        "WD Black SN850",
        "Crucial P3",
        "Kingston NV2",
        "Seagate FireCuda 530"
    ],

    "Processor": [
        "Intel Core i5-14600K",
        "Intel Core i7-14700K",
        "AMD Ryzen 7 7800X",
        "AMD Ryzen 9 7900X",
        "Intel Core i9-14900K"
    ],

    "Graphics Card": [
        "NVIDIA RTX 4060",
        "NVIDIA RTX 4070",
        "AMD Radeon RX 7800 XT",
        "NVIDIA RTX 4080",
        "AMD Radeon RX 7900 XTX"
    ]
}

price_ranges = {
    "Laptop" : (800, 2500),
    "Monitor" : (150, 900),
    "Keyboard": (30, 200),
    "Mouse": (20, 150),
    "SSD": (50, 350),
    "Processor": (200, 800),
    "Graphics Card": (300, 1800)
}

def seed_products(total_products = 500):
    db: Session = SessionLocal()

    try:

        suppliers = db.query(Supplier).all()

        if not suppliers:
            print("No suppliers found.")
            return

        for _ in range(total_products):
            category = random.choice(list(products.keys()))
            product_name = random.choice(products[category])
            min_price, max_price = price_ranges[category]
            supplier = random.choice(suppliers)

            product = Product(
                product_name = product_name,
                category = category,
                price = round(random.uniform(min_price, max_price), 2),
                quantity = random.randint(10, 500),
                supplier_id = supplier.id
            )
            db.add(product)
        db.commit()

        print(f"{total_products} products inserted successfully.")

    except Exception as e:

        db.rollback()
        print("Error", e)
    finally:
        db.close()

if __name__ == "__main__":
    seed_products()