from typing import Sequence

from models import Client
from sqlalchemy.orm import Session
from sqlalchemy import select


class ClientRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_clients(self) -> Sequence[Client | None]:
        """Получить список всех клиентов"""
        return self.session.scalars(select(Client)).all()

    def get_client(self, id: int) -> Client | None:
        """Получить клиента по id"""
        return self.session.get(Client, id)

    def get_client_by_credit_card(self, client_credit_card: str) -> Client:
        """Получить клиента по номеру банковской карты"""
        return self.session.scalar(select(Client).where(Client.credit_card == client_credit_card))

    def add_client(self, name: str, surname: str, credit_card: str, car_number: str) -> Client:
        """Добавить клиента"""
        
        client_obj = Client(
            name=name,
            surname=surname,
            credit_card=credit_card,
            car_number=car_number
        )
        self.session.add(client_obj)
        self.session.flush()
        return client_obj

