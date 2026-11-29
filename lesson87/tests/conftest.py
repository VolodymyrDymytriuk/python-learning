from copy import deepcopy

import pytest

from services import car_service, product_service

from fastapi.testclient import TestClient

from collections.abc import Iterator

from main import app
from dependencies.request_context import get_request_context



# Зберігаємо початкові дані
INITIAL_CARS = deepcopy(car_service.cars)
INITIAL_PRODUCTS = deepcopy(product_service.products)

@pytest.fixture
def context_events() -> list[str]:
    return []


@pytest.fixture(autouse=True)
def isolated_data(monkeypatch: pytest.MonkeyPatch) -> None:

    monkeypatch.setattr(
        car_service,
        "cars",
        deepcopy(INITIAL_CARS)
    )

    monkeypatch.setattr(
        product_service,
        "products",
        deepcopy(INITIAL_PRODUCTS)
    )
@pytest.fixture
def client(
    context_events: list[str]
) -> Iterator[TestClient]:

    def fake_request_context() -> Iterator[dict[str, str]]:
        context_events.append("OPEN")

        try:
            yield {
                "status": "connected",
                "resource": "mock-database"
            }
        finally:
            context_events.append("CLOSE")

    app.dependency_overrides[
        get_request_context
    ] = fake_request_context

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()