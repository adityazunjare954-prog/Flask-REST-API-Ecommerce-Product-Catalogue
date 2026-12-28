
import time

from flask import Blueprint, current_app, jsonify, request


api = Blueprint("api", __name__)


def get_inventory():
    return current_app.config["INVENTORY"]


@api.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "message": "E-commerce Product Catalogue API is running"
    }), 200


@api.route("/products", methods=["GET"])
def get_products():
    start_time = time.perf_counter()

    inventory = get_inventory()

    products = inventory.get_all_products()

    search = request.args.get("search")
    category = request.args.get("category")

    if search:
        products = [
            product for product in products
            if search.lower() in product["name"].lower()
            or search.lower() in product["brand"].lower()
        ]

    if category:
        products = [
            product for product in products
            if product["category"].lower() == category.lower()
        ]

    execution_time = time.perf_counter() - start_time

    return jsonify({
        "success": True,
        "total_records": len(products),
        "execution_time_seconds": round(execution_time, 6),
        "products": products
    }), 200


@api.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = get_inventory().get_product(product_id)

    if product is None:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404

    return jsonify({
        "success": True,
        "product": product
    }), 200


@api.route("/products", methods=["POST"])
def add_product():
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Content-Type must be application/json"
        }), 415

    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "success": False,
            "error": "Invalid or empty JSON payload"
        }), 400

    try:
        product = get_inventory().add_product(data)

        return jsonify({
            "success": True,
            "message": "Product added successfully",
            "product": product
        }), 201

    except ValueError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except OSError:
        return jsonify({
            "success": False,
            "error": "Unable to save product data"
        }), 500


@api.route("/products/summary", methods=["GET"])
def product_summary():
    inventory = get_inventory()

    return jsonify({
        "success": True,
        "total_products": inventory.get_total_products(),
        "inventory_value": inventory.get_inventory_value()
    }), 200


@api.route("/products/price", methods=["GET"])
def filter_price():
    try:
        minimum = float(request.args.get("minimum", 0))
        maximum = float(request.args.get("maximum", 50000))

        products = get_inventory().filter_by_price(minimum, maximum)

        return jsonify({
            "success": True,
            "total_records": len(products),
            "products": products
        }), 200

    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "error": "Invalid price range"
        }), 400
