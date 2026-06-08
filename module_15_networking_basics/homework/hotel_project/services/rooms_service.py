from typing import List
import logging

from models.room import Room


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('errors_rooms_service')

class RoomError(Exception):
    pass

class RoomsService:
    def __init__(self, rooms_repo):
        self.rooms_repo = rooms_repo

    def get_all_rooms(self) -> List:
        """Получить список всех комнат из БД"""

        try:
            result = self.rooms_repo.get_all_rooms()
            if not result:
                return []
            return [Room(room_id=r[0], room_floor=r[1], room_beds=r[2], guest_num=r[3], price=r[4]).to_dict() for r in result]
        except Exception as e:
            logger.error(f'ошибка добавления комнаты {e}')
            raise

    def get_available_rooms(self, guest_num, order_check_in, order_check_out) -> List:
        """Получить список всех комнат подходящих под параметры"""

        try:
            result = self.rooms_repo.get_available_rooms(guest_num, order_check_in, order_check_out)
            if not result:
                return []
            return [Room(room_id=r[0], room_floor=r[1], room_beds=r[2], guest_num=r[3], price=r[4]).to_dict() for r in result]
        except Exception as e:
            logger.error(f'ошибка добавления комнаты {e}')
            raise

    def add_room(self, room_floor: int, room_beds: int, guest_num: int, price: int):
        """Добавить новую комнату в отель"""

        try:
            self.rooms_repo.add_room(room_floor, room_beds, guest_num, price)
            return self.get_all_rooms()
        except Exception as e:
            logger.error(f'ошибка добавления комнаты {e}')
            raise

    def _is_booked(self, room_id: int, order_check_in: int, order_check_out: int):
        """Проверка, забронирована ли комната в отеле на эти даты"""

        try:
            return self.rooms_repo.is_booked(room_id, order_check_in, order_check_out)
        except Exception as e:
            logger.error(f'ошибка проверки брони комнаты {e}')
            raise

    def book_room(self, room_id: int, first_name: str, last_name: str, check_in: int, check_out: int):
        """Забронировать комнату в отеле"""

        if self.rooms_repo.is_booked(room_id, check_in, check_out):
            raise RoomError(f'комната {room_id} уже забронирована на эти даты')

        try:
            self.rooms_repo.book_room(room_id, first_name, last_name, check_in, check_out)
        except Exception as e:
            logger.error(f'ошибка бронирования комнаты {e}')
            raise

    def delete_booking(self, booking_id: int) -> bool:
        """Удалить бронь комнаты в отеле"""

        try:
            result = self.rooms_repo.delete_booking(booking_id)
            return result
        except Exception as e:
            logger.error(f'ошибка удаления брони комнаты {e}')
            raise






