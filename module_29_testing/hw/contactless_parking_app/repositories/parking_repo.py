from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Parking


class ParkingRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_parking_for_update(self, id: int) -> Parking | None:
        """Получить клиента по id"""
        return self.session.scalar(
            select(Parking).where(Parking.id == id).with_for_update()
        )

    def get_parking_by_address(self, address: str) -> Sequence[Parking]:
        """Получить паркинг по адрессу"""
        stmt = select(Parking).where(Parking.address == address)

        return self.session.scalars(stmt).all()

    def add_parking(
        self, address: str, opened: bool, count_available_places: int, count_places: int
    ) -> Parking | None:
        """Добавить парковочную зону"""

        parking_obj = Parking(
            address=address,
            opened=opened,
            count_places=count_places,
            count_available_places=count_available_places,
        )
        self.session.add(parking_obj)
        self.session.flush()

        return parking_obj

    def get_parking(self, id: int) -> Parking | None:
        """Получить паркинг по id"""
        return self.session.get(Parking, id)
