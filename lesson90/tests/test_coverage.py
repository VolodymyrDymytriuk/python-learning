from fastapi.testclient import TestClient
from dependencies.request_context import get_request_context

def test_search_car_not_found(client: TestClient):
    response = client.get("/cars?search=Ferrari")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 0
    assert data["items"] == []
    assert data["has_next"] is False


def test_patch_product_null(client: TestClient):
    response = client.patch(
        "/products/1",
        json={"price": None}
    )

    assert response.status_code == 422

    get_response = client.get("/products/1")

    assert get_response.status_code == 200
    assert get_response.json()["price"] == 90


def test_search_product_not_found(client: TestClient):
    response = client.get("/products?search=Fish")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 0
    assert data["items"] == []
    assert data["has_next"] is False


def test_request_context_lifecycle(capsys):
    generator = get_request_context()

    try:
        context = next(generator)

        assert context["status"] == "connected"
        assert context["resource"] == "test-database"
    finally:
        generator.close()

    output = capsys.readouterr().out

    assert "OPEN resource" in output
    assert "CLOSE resource" in output