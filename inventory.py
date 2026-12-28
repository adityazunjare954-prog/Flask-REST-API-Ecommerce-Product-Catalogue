
import json
from pathlib import Path

from app.validators import validate_product


class Inventory:

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.products = {}
        self.load_products()

    def load_products(self):
        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            return

        if self.file_path.stat().st_size == 0:
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid product JSON file: {error}"
            ) from error

        if not isinstance(data, list):
            raise ValueError("Product data must be a JSON list")

        for item in data:
            validate_product(item)

            product_id = item["product_id"]

            if product_id in self.products:
                raise ValueError("Duplicate product ID found")

            self.products[product_id] = item

    def save_products(self):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        temporary_path = self.file_path.with_suffix(".tmp")

        with open(temporary_path, "w", encoding="utf-8") as file:
            json.dump(
                list(self.products.values()),
                file,
                indent=4
            )

        temporary_path.replace(self.file_path)

    def add_product(self, data):
        validate_product(data)

        product_id = data["product_id"]

        if product_id in self.products:
            raise ValueError("Product ID already exists")

        product = data.copy()
        self.products[product_id] = product

        try:
            self.save_products()
        except OSError:
            del self.products[product_id]
            raise

        return product

    def get_product(self, product_id):
        return self.products.get(product_id)

    def get_all_products(self):
        return list(self.products.values())

    def search_products(self, keyword):
        keyword = keyword.strip().lower()

        return [
            product
            for product in self.products.values()
            if keyword in product["name"].lower()
            or keyword in product["brand"].lower()
        ]

    def filter_by_category(self, category):
        return [
            product
            for product in self.products.values()
            if product["category"].lower() == category.strip().lower()
        ]

    def filter_by_price(self, minimum, maximum):
        if minimum < 0 or maximum < minimum:
            raise ValueError("Invalid price range")

        return [
            product
            for product in self.products.values()
            if minimum <= product["price"] <= maximum
        ]

    def get_total_products(self):
        return len(self.products)

    def get_inventory_value(self):
        return round(
            sum(
                product["price"] * product["stock"]
                for product in self.products.values()
            ),
            2
        )
