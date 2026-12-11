import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    "url",
    [
        "/cars?limit=1",
        "/cars?limit=100",
        "/cars?skip=1000",
        "/products?limit=1",
        "/products?limit=100",
        "/products?skip=1000"
    ]
)
def test_valid_boundary_values(
    client: TestClient,
    url: str
):
    response = client.get(url)

    assert response.status_code == 200

@pytest.mark.parametrize(
    "url",
    [
        "/cars?limit=0",
        "/cars?limit=101",
        "/cars?skip=-1",
        "/cars?skip=1001",
        "/cars?min_year=1899",
        "/cars?min_year=2028",
        "/products?min_price=0",
        "/products?max_price=-1",
        "/products?limit=101"
    ]
)
def test_invalid_boundary_values(
    client: TestClient,
    url: str
):
    response = client.get(url)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "url, expected_total",
    [
        ("/products", 4),
        ("/products?min_price=100", 2),
        ("/products?max_price=150", 3),
        ("/products?min_price=100&max_price=150", 1),
        ("/products?min_price=90&max_price=90", 1)
    ]
)

def test_product_filter_branches(
    client: TestClient,
    url: str,
    expected_total: int
):
    response = client.get(url)

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == expected_total
    assert len(data["items"]) == expected_total

def test_car_search_too_long(client: TestClient):
    search = "A" * 31

    response = client.get(
        "/cars",
        params={"search": search}
    )

    assert response.status_code == 422


def test_product_search_too_long(client: TestClient):
    search = "B" * 51

    response = client.get(
        "/products",
        params={"search": search}
    )

    assert response.status_code == 422

def test_car_search_(client: TestClient):
    search = "A" * 30

    response = client.get(
        "/cars",
        params={"search": search}
    )

    assert response.status_code == 200


def test_product_search(client: TestClient):
    search = "B" * 50

    response = client.get(
        "/products",
        params={"search": search}
    )

    assert response.status_code == 200

def test_patch_product_not_found(client: TestClient):
    response = client.patch(
        "/products/999",
        json={"price": 150}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"

def test_patch_car(client: TestClient):
    response = client.patch(
        "/cars/1",
        json={}
    )

    assert response.status_code == 200

    data = response.json()
    
    assert data["brand"] == "Jeep"
    assert data["year"] == 2015
    assert data["price"] == 45000


def test_cars_empty_page(client: TestClient):
    response = client.get("/cars?skip=1000")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 4
    assert data["skip"] == 1000
    assert data["items"] == []
    assert data["has_next"] is False