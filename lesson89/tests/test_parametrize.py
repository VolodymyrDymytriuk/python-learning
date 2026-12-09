import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    "url, expected_ids",
    [
        ("/cars?min_year=2020", [2, 3]),
        ("/cars?max_year=2018", [1, 4]),
        ("/cars?min_year=2024", []),
        ("/cars?min_year=2020&max_year=2023", [2, 3])
    ]
)
def test_car_filters(
    client: TestClient,
    url: str,
    expected_ids: list[int]
):
    response = client.get(url)

    assert response.status_code == 200

    data = response.json()

    actual_ids = [car["id"] for car in data["items"]]

    assert actual_ids == expected_ids
    assert data["total"] == len(expected_ids)

@pytest.mark.parametrize(
    "url",
    [
        "/cars?skip=-1",
        "/cars?limit=0",
        "/cars?limit=101",
        "/cars?skip=1001",
        "/cars?min_year=2025&max_year=2020",
        "/products?min_price=200&max_price=100"
    ]
)
def test_invalid_query_params(
    client: TestClient,
    url: str
):
    response = client.get(url)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "url, expected_ids",
    [
        ("/products?min_price=100", [2, 3]),
        ("/products?max_price=90", [1, 4]),
        ("/products?min_price=100&max_price=150", [3]),
        ("/products?min_price=500", [])
    ]
)
def test_product_price_filters(
    client: TestClient,
    url: str,
    expected_ids: list[int]
):
    response = client.get(url)

    assert response.status_code == 200

    data = response.json()

    actual_ids = [
        product["id"]
        for product in data["items"]
    ]

    assert actual_ids == expected_ids
    assert data["total"] == len(expected_ids)

@pytest.mark.parametrize(
    "url",
    [
        "/products?min_price=0",
        "/products?max_price=-10",
        "/products?min_price=200&max_price=100",
        "/products?min_price=abc"
    ]
)
def test_invalid_product_price_filters(
    client: TestClient,
    url: str
):
    response = client.get(url)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "url, expected_message",
    [
        ("/cars/999", "Car not found"),
        ("/products/999", "Product not found")
    ]
)
def test_not_found(
    client: TestClient,
    url: str,
    expected_message: str
):
    response = client.get(url)

    assert response.status_code == 404

    assert response.json()["detail"] == expected_message

@pytest.mark.parametrize(
    "field, new_value",
    [
        ("brand", "Toyota"),
        ("year", 2022),
        ("price", 38000)
    ]
)
def test_patch_car_fields(
    client: TestClient,
    field: str,
    new_value: str | int
):
    original_response = client.get("/cars/1")

    assert original_response.status_code == 200

    original_car = original_response.json()

    response = client.patch(
        "/cars/1",
        json={field: new_value}
    )

    assert response.status_code == 200

    updated_car = response.json()

    assert updated_car[field] == new_value

    for key in ("brand", "year", "price"):
        if key != field:
            assert updated_car[key] == original_car[key]