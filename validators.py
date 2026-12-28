
def validate_product(data):

    if not isinstance(data, dict):
        raise ValueError("Product data must be a JSON object")

    required_fields = [
        "product_id",
        "name",
        "category",
        "price",
        "stock",
        "brand"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")

    if not isinstance(data["product_id"], int) or isinstance(data["product_id"], bool):
        raise ValueError("Product ID must be an integer")

    if data["product_id"] <= 0:
        raise ValueError("Product ID must be greater than zero")

    for field in ["name", "category", "brand"]:
        if not isinstance(data[field], str) or not data[field].strip():
            raise ValueError(f"{field} must be a non-empty string")

    if not isinstance(data["price"], (int, float)) or isinstance(data["price"], bool):
        raise ValueError("Price must be numeric")

    if data["price"] < 0:
        raise ValueError("Price cannot be negative")

    if not isinstance(data["stock"], int) or isinstance(data["stock"], bool):
        raise ValueError("Stock must be an integer")

    if data["stock"] < 0:
        raise ValueError("Stock cannot be negative")

    return True
