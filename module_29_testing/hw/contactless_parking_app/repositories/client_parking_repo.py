from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import ClientParking


class ClientParkingRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_client_parking(
        self, client_id: int, parking_id: int
    ) -> ClientParking | None:
        """Получить клиента на паркинге"""
        stmt = select(ClientParking).where(
            ClientParking.client_id == client_id, ClientParking.parking_id == parking_id
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def add_client_parking(
        self, client_id: int, parking_id: int, time_in: datetime, time_out=None
    ) -> ClientParking:
        """Добавление объекта ClientParking"""

        client_parking_obj = ClientParking(
            client_id=client_id,
            parking_id=parking_id,
            time_in=time_in,
            time_out=time_out,
        )
        self.session.add(client_parking_obj)
        self.session.flush()
        return client_parking_obj

    def update_client_parking(self, client_parking_obj: ClientParking) -> ClientParking:
        """Обновление данных в ClientParking"""

        self.session.add(client_parking_obj)
        self.session.flush()
        return client_parking_obj
