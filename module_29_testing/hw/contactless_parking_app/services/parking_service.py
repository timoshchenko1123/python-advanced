from typing import Sequence
import re 

from models import Parking
from repositories.parking_repo import ParkingRepository
from exceptions import ParkingAlreadyExistsError, ParkingNotFoundError
from schemas import ParkingCreate


class ParkingService:
    def __init__(self, parking_repo: ParkingRepository) -> None:
        self.parking_repo = parking_repo

    def add_parking(self, payload: ParkingCreate) -> Parking | None:
        """Добавить парковочную зону"""

        if self.parking_repo.get_parking_by_address(payload.address.strip().lower()):
            raise ParkingAlreadyExistsError(message="Паркинг по такому адрессу уже существует")

        return self.parking_repo.add_parking(
            address=payload.address,
            opened=payload.opened,
            count_places=payload.count_places,
            count_available_places=payload.count_places
            )


    def get_parking(self, id: int) -> Parking | None:
        """Получить паркинг по id"""
        
        parking = self.parking_repo.get_parking(id)
        if not parking:
            raise ParkingNotFoundError()
        return parking
