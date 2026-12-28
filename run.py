
import random
import time
from pathlib import Path

from app import create_app


BASE_DIR = Path(__file__).resolve().parent


def generate_products(count=10000):
    random.seed(42)

    categories = [
        "Electronics",
        "Books",
        "Clothing",
        "Home",
        "Sports"
    ]

    brands = [
        "Samsung",
        "Apple",
        "Nike",
        "Adidas",
        "HP",
        "Dell",
        "Sony",
        "Lenovo"
    ]

    products = []

    for product_id in range(1, count + 1):
        products.append({
            "product_id": product_id,
            "name": f"Product {product_id}",
            "category": random.choice(categories),
            "price": round(random.uniform(100, 50000), 2),
            "stock": random.randint(0, 200),
            "brand": random.choice(brands)
        })

    return products


def main():
    print("=" * 55)
    print(" FLASK REST API - E-COMMERCE PRODUCT CATALOGUE")
    print("=" * 55)

    app = create_app()

    inventory = app.config["INVENTORY"]

    if inventory.get_total_products() == 0:
        print("\nGenerating 10,000 product records...")

        start_time = time.perf_counter()

        for product in generate_products(
            app.config["RECORD_COUNT"]
        ):
            inventory.products[product["product_id"]] = product

        inventory.save_products()

        elapsed = time.perf_counter() - start_time

        print("Products generated:", inventory.get_total_products())
        print("Generation time:", round(elapsed, 4), "seconds")

    print("\nInventory loaded successfully!")
    print("Total products:", inventory.get_total_products())
    print("Inventory value:", inventory.get_inventory_value())

    print("\nAPI Endpoints:")
    print("GET  /health")
    print("GET  /products")
    print("GET  /products/<product_id>")
    print("POST /products")
    print("GET  /products/summary")
    print("GET  /products/price?minimum=1000&maximum=10000")

    print("\nStarting Flask API server...")

    app.run(
        host=app.config["HOST"],
        port=app.config["PORT"],
        debug=app.config["DEBUG"]
    )


if __name__ == "__main__":
    main()

