
import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATA_FILE": str(tmp_path / "products.json")
    })

    return app.test_client()


@pytest.fixture
def sample_product():
    return {
        "product_id": 1,
        "name": "Laptop",
        "category": "Electronics",
        "price": 50000,
        "stock": 10,
        "brand": "HP"
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["success"] is True


def test_get_all_products(client):
    response = client.get("/products")

    assert response.status_code == 200
    assert response.json["total_records"] == 0


def test_add_product(client, sample_product):
    response = client.post("/products", json=sample_product)

    assert response.status_code == 201
    assert response.json["success"] is True


def test_get_product(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.get("/products/1")

    assert response.status_code == 200
    assert response.json["product"]["name"] == "Laptop"


def test_product_not_found(client):
    response = client.get("/products/999")

    assert response.status_code == 404


def test_duplicate_product(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.post("/products", json=sample_product)

    assert response.status_code == 400


def test_missing_product_field(client):
    response = client.post(
        "/products",
        json={"product_id": 1, "name": "Laptop"}
    )

    assert response.status_code == 400


def test_negative_price(client, sample_product):
    sample_product["price"] = -100

    response = client.post("/products", json=sample_product)

    assert response.status_code == 400


def test_invalid_content_type(client):
    response = client.post(
        "/products",
        data="not json",
        content_type="text/plain"
    )

    assert response.status_code == 415


def test_empty_json_payload(client):
    response = client.post(
        "/products",
        data="",
        content_type="application/json"
    )

    assert response.status_code == 400


def test_product_summary(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.get("/products/summary")

    assert response.status_code == 200
    assert response.json["total_products"] == 1


def test_filter_by_price(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.get(
        "/products/price?minimum=10000&maximum=60000"
    )

    assert response.status_code == 200
    assert response.json["total_records"] == 1


def test_invalid_price_filter(client):
    response = client.get(
        "/products/price?minimum=10000&maximum=1000"
    )

    assert response.status_code == 400


def test_search_products(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.get("/products?search=Laptop")

    assert response.status_code == 200
    assert response.json["total_records"] == 1


def test_filter_by_category(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.get("/products?category=Electronics")

    assert response.status_code == 200
    assert response.json["total_records"] == 1


def test_persistence(client, sample_product):
    client.post("/products", json=sample_product)

    response = client.get("/products/1")

    assert response.json["product"]["product_id"] == 1
