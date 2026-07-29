# Seed Inventory

# Generates inventory records by connecting products with warehouses

import random

from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.inventory import Inventory

def seed_inventory():

    db: Session = SessionLocal()

    try: 

        products = db.query(Product).all()
        warehouses = db.query(Warehouse).all()

        if not products or not warehouses:
            print("Products or Warhouses not found.")
            return

        for product in products:
            number_of_warehouses = random.randint(1, 3)
            selected_warehouses = random.sample(
                warehouses,
                number_of_warehouses
            )

            for warehouse in selected_warehouses:
                inventory = Inventory(
                    product_id = product.id,
                    warehouse_id = warehouse.id,
                    stock_quantity = random.randint(20, 300)
                ,
                    reorder_level = random.randint(20, 80)
                )
                db.add(inventory)
            db.commit()

            inventory_count = db.query(Inventory).count()

            print(f"✅ Inventory records inserted successfully.")
            print(f"📦 Total inventory records: {inventory_count}")


    except Exception as e:
        db.rollback()
        print("Error", e)

    finally:
        db.close()

if __name__ == "__main__":
    seed_inventory()
