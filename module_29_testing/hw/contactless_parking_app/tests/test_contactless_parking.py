from datetime import datetime

import factory
import pytest
from fastapi.testclient import TestClient


class ClientFactory(factory.Factory):
    class Meta:
        model = dict

    name = factory.Faker("first_name")
    surname = factory.Faker("last_name")
    credit_card = factory.Faker("credit_card", min_length=16)
    car_number = factory.Faker("car_number", min_length=7, max_length=10)


class ParkingFactory(factory.Factory):
    class Meta:
        model = dict

    address = factory.Faker("address")
    opened = factory.Faker("pybool")
    count_places = factory.Faker("pyint", min_value=5, max_value=100)


DATA_FOR_CLIENT_PARKING_CREATE = {"client_id": 1, "parking_id": 1}


def test_add_client(client: TestClient):
    """Создать клиента"""

    response = client.post(
        "/clients",
        json=ClientFactory(credit_card="5431736952358693", car_number="5432bj6"),
    )
    data = response.json()

    assert response.status_code == 201
    assert "id" in data, "отсутствует атрибут id в ответе приложения"


def test_add_parking(client: TestClient):
    """Создание парковки"""

    response = client.post("/parkings", json=ParkingFactory(opened=True))
    data = response.json()

    assert response.status_code == 201
    assert "id" in data, "отсутствует атрибут id в ответе приложения"
    assert (
        data["count_available_places"] == data["count_places"]
    ), "количество свободных мест парковки не совпадает с кол-вом всех мест"


@pytest.mark.parking
def test_check_in_to_the_parking_lot(client: TestClient):
    """Заезд на парковку"""

    client_response = client.post(
        "/clients",
        json=ClientFactory(credit_card="5431736952358693", car_number="5432bj6"),
    )
    parking_response = client.post("/parkings", json=ParkingFactory(opened=True))
    count_available_places = parking_response.json().get("count_available_places")

    assert (
        client_response.json().get("credit_card") is not None
    ), "У клиента отсутствует кредитная карта"
    # в проде не возвращают кредитную карту, или ставят "****"
    assert parking_response.json().get("opened") is True, "парковка закрыта"

    response = client.post("/client_parking", json=DATA_FOR_CLIENT_PARKING_CREATE)
    data = response.json()

    parking_id = parking_response.json().get("id")
    parking_response = client.get(f"/parkings/{parking_id}")
    count_available_places_new = parking_response.json().get("count_available_places")
    assert (
        count_available_places_new == count_available_places - 1
    ), "Свободные места не уменьшились при заезде"

    assert response.status_code == 201
    for key in ["id", "client_id", "parking_id", "time_in"]:
        assert data[key] is not None, f"отсутствует атрибут {key} в ответе приложения"


@pytest.mark.parking
def test_exit_from_the_parking_lot(client: TestClient):
    """Выезд с парковки"""

    client.post(
        "/clients",
        json=ClientFactory(credit_card="5431736952358693", car_number="5432bj6"),
    )
    parking_response = client.post("/parkings", json=ParkingFactory(opened=True))
    client.post("/client_parking", json=DATA_FOR_CLIENT_PARKING_CREATE)
    parking_id = parking_response.json().get("id")
    parking_response = client.get(f"/parkings/{parking_id}")

    count_available_places = parking_response.json().get("count_available_places")

    response = client.put("/client_parking", json=DATA_FOR_CLIENT_PARKING_CREATE)
    data = response.json()

    parking_response = client.get(f"/parkings/{parking_id}")
    count_available_places_new = parking_response.json().get("count_available_places")
    assert (
        count_available_places_new == count_available_places + 1
    ), "Свободные места не увеличились при выезде"

    assert response.status_code == 200
    for key in ["id", "client_id", "parking_id", "time_in", "time_out"]:
        assert data[key] is not None, f"отсутствует атрибут {key} в ответе приложения"
    assert datetime.fromisoformat(data["time_out"]) >= datetime.fromisoformat(
        data["time_in"]
    ), "время выезда меньше времени заезда"


@pytest.mark.parametrize(
    "route, need_status_code", [("/clients", 200), ("/parkings", 200)]
)
def test_status_codes_for_get_methodes(route, need_status_code, client: TestClient):
    """Проверка статус кодов get-методов"""

    client.post(
        "/clients",
        json=ClientFactory(credit_card="5431736952358693", car_number="5432bj6"),
    )
    client.post("/parkings", json=ParkingFactory(opened=True))

    response = client.get(f"{route}/{1}")
    assert response.status_code == need_status_code
