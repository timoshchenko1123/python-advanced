from datetime import datetime, timezone

from exceptions import (
    ClientCardNumberNotFoundError,
    ClientNotFoundError,
    ClientParkingAlreadyExistsError,
    ClientParkingNotFoundError,
    NoFreePlacesError,
    ParkingClosedError,
    ParkingNotFoundError,
)
from models import Client, ClientParking, Parking
from repositories.client_parking_repo import ClientParkingRepository
from repositories.client_repo import ClientRepository
from repositories.parking_repo import ParkingRepository
from schemas import ClientParkingCreate


class ClientParkingService:
    def __init__(
        self,
        client_parking_repo: ClientParkingRepository,
        client_repo: ClientRepository,
        parking_repo: ParkingRepository,
    ) -> None:
        self.client_parking_repo = client_parking_repo
        self.client_repo = client_repo
        self.parking_repo = parking_repo

    def check_in_to_the_parking_lot(
        self, payload: ClientParkingCreate
    ) -> ClientParking:
        """Заезд на парковку"""

        if not self.client_repo.get_client(payload.client_id):
            raise ClientNotFoundError()

        parking = self.parking_repo.get_parking_for_update(payload.parking_id)
        if not parking:
            raise ParkingNotFoundError()
        if parking.opened is False:
            raise ParkingClosedError()
        if parking.count_available_places < 1:
            raise NoFreePlacesError()

        client_parking = self.client_parking_repo.get_client_parking(
            payload.client_id, payload.parking_id
        )
        if client_parking and client_parking.time_out is None:
            raise ClientParkingAlreadyExistsError()

        parking.count_available_places -= 1

        return self.client_parking_repo.add_client_parking(
            client_id=payload.client_id,
            parking_id=payload.parking_id,
            time_in=datetime.now(timezone.utc),
            time_out=None,
        )

    def exit_from_the_parking_lot(self, payload: ClientParkingCreate) -> ClientParking:
        """Выезд с парковки"""

        client = self.client_repo.get_client(payload.client_id)
        if not client:
            raise ClientNotFoundError()
        parking = self.parking_repo.get_parking_for_update(payload.parking_id)
        if not parking:
            raise ParkingNotFoundError()
        client_parking = self.client_parking_repo.get_client_parking(
            payload.client_id, payload.parking_id
        )
        if not client_parking:
            raise ClientParkingNotFoundError()
        if client_parking.time_out:
            raise ClientParkingNotFoundError(
                message="Этот клиент уже выехал с данной парковки"
            )

        if not client.credit_card:
            raise ClientCardNumberNotFoundError()
        self._payment_for_parking(client, parking)

        parking.count_available_places += 1
        client_parking.time_out = datetime.today()
        return self.client_parking_repo.update_client_parking(client_parking)

    def _payment_for_parking(self, client: Client, parking: Parking) -> None:
        """Оплата парковки"""

        # здесь должна быть логика оплаты парковки, списания денег у клиента
        return
