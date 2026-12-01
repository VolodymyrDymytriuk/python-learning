import pytest

from unittest.mock import Mock
from fastapi.testclient import TestClient

from services import car_service, product_service


def test_get_car_with_mock(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch
):
    # Створюємо підмінений сервіс
    fake_service = Mock(
        return_value={
            "id": 1,
            "brand": "Mock Jeep",
            "year": 2020,
            "price": 44000
        }
    )

    # Тимчасово замінюємо справжню функцію
    monkeypatch.setattr(
        car_service,
        "get_car_by_id",
        fake_service
    )

    # Виконуємо HTTP-запит
    response = client.get("/cars/1")

    # Перевіряємо результат
    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["brand"] == "Mock Jeep"
    assert data["year"] == 2020
    assert data["price"] == 44000

    # Перевіряємо виклик сервісу
    fake_service.assert_called_once_with(1)

def test_get_car_not_found_mock(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch
):
    fake_service = Mock(return_value=None)

    monkeypatch.setattr(
        car_service,
        "get_car_by_id",
        fake_service
    )

    response = client.get("/cars/999")

    assert response.status_code == 404

    assert response.json()["detail"] == "Car not found"

    fake_service.assert_called_once_with(999)


def test_patch_product_with_mock(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch
):
    fake_update = Mock(
        return_value={
            "id": 1,
            "name": "Milk",
            "price": 105
        }
    )

    monkeypatch.setattr(
        product_service,
        "update_product",
        fake_update
    )

    response = client.patch(
        "/products/1",
        json={"price": 105}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Milk"
    assert data["price"] == 105

    fake_update.assert_called_once_with(
        1,
        {"price": 105.0}
    )

def test_patch_product_not_found_mock(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch
):
    # Створюємо підмінений сервіс
    fake_service = Mock(
        return_value={
            "id": 1,
            "name": "Test Cheese",
            "price": 200
        }
    )

    # Тимчасово замінюємо справжню функцію
    monkeypatch.setattr(
        product_service,
        "get_product_by_id",
        fake_service
    )

    # Виконуємо HTTP-запит
    response = client.get("/products/1")

    # Перевіряємо результат
    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Test Cheese"
    assert data["price"] == 200

    # Перевіряємо виклик сервісу
    fake_service.assert_called_once_with(1)

def test_get_cars_list_with_mock(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch
):
    # Створюємо підмінений сервіс
    fake_service = Mock(
        return_value={
            "total": 1,
            "skip": 0,
            "limit": 10,
            "has_next": False,
            "items": [
                {
                    "id": 1,
                    "brand": "Mock Toyota",
                    "year": 2022,
                    "price": 35000
                }
            ]
        }
    )

    # Підміняємо get_all_cars
    monkeypatch.setattr(
        car_service,
        "get_all_cars",
        fake_service
    )

    # Запитуємо список автомобілів
    response = client.get("/cars")

    assert response.status_code == 200

    data = response.json()

    # Перевіряємо пагінацію
    assert data["total"] == 1
    assert data["skip"] == 0
    assert data["limit"] == 10
    assert data["has_next"] is False

    # Перевіряємо автомобіль
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == 1
    assert data["items"][0]["brand"] == "Mock Toyota"

    # Перевіряємо аргументи сервісу
    fake_service.assert_called_once_with(
        search=None,
        min_year=None,
        max_year=None,
        skip=0,
        limit=10
    )


def test_get_product_not_found_mock(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch
):
    fake_update = Mock(return_value=None)

    monkeypatch.setattr(
        product_service,
        "update_product",
        fake_update
    )

    response = client.patch(
            "/products/999",
            json={"price": 150}
        )
    
    
    assert response.status_code == 404

    assert response.json()["detail"] == "Product not found"

    fake_update.assert_called_once_with(
            999,
            {"price": 150.0}
        )

 