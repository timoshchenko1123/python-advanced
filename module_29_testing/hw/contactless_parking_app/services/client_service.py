from typing import Sequence

from exceptions import ClientAlreadyExistsError, ClientNotFoundError
from models import Client
from repositories.client_repo import ClientRepository
from schemas import ClientCreate


class ClientService:
    def __init__(self, client_repo: ClientRepository) -> None:
        self.client_repo = client_repo

    def get_clients(self) -> Sequence[Client | None]:
        """Получить список всех клиентов"""
        return self.client_repo.get_clients()

    def get_client(self, id: int) -> Client | None:
        """Получить клиента по id"""

        client: Client | None = self.client_repo.get_client(id)
        if not client:
            raise ClientNotFoundError()
        return client

    def add_client(self, payload: ClientCreate) -> Client | None:
        """Добавить клиента"""

        if self.client_repo.get_client_by_credit_card(payload.credit_card):
            raise ClientAlreadyExistsError(
                message="Клиент с такой кредитной картой уже существует"
            )

        return self.client_repo.add_client(
            name=payload.name,
            surname=payload.surname,
            credit_card=payload.credit_card,
            car_number=payload.car_number,
        )
