import sqlite3


class RoomsRepository:
    def __init__(self, db_path):
        self.db_path = db_path

    def get_all_rooms(self):
        """Получить список всех комнат из БД"""

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            rows = cursor.execute("select * from rooms_tb")
            return rows.fetchall()

    def get_available_rooms(self, guest_num, order_check_in, order_check_out):
        """Получить список всех комнат подходящих под параметры"""

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
            select * from rooms_tb
                where guest_num >= ?
                and room_id not in (
                select room_id from bookings_tb
                    where check_in < ? and check_out > ?)
            """, (guest_num, order_check_out, order_check_in, ))
            return cursor.fetchall()

    def add_room(self, floor: int, beds: int, guest_num: int, price: int):
        """Добавить комнату в БД"""

        with sqlite3.connect(self.db_path) as conn:
            try:
                cursor = conn.cursor()
                cursor.execute("""
                insert into rooms_tb (room_floor, room_beds, guest_num, price) 
                values (?, ?, ?, ?)
                """, (floor, beds, guest_num, price, ))
                conn.commit()
            except sqlite3.Error:
                conn.rollback()
                raise

    def is_booked(self, room_id: int, order_check_in: int, order_check_out: int):
        """Проверка, забронирована ли комната в отеле на эти даты"""

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            result = cursor.execute("""
            select 1 from bookings_tb
                where room_id = ?
                and (check_in < ? and check_out > ?)
            """, (room_id, order_check_out, order_check_in, )).fetchone()

            return result is not None

    def book_room(self, room_id: int, first_name: str, last_name: str, check_in: int, check_out: int):
        """Забронировать комнату в отеле"""

        with sqlite3.connect(self.db_path) as conn:
            try:
                cursor = conn.cursor()
                cursor.execute("""
                insert into bookings_tb (room_id, first_name, last_name, check_in, check_out)
                values (?, ?, ?, ?, ?)
                """, (room_id, first_name, last_name, check_in, check_out, ))
                conn.commit()
            except sqlite3.Error:
                conn.rollback()
                raise

    def delete_booking(self, booking_id: int):
        """Удалить бронь комнаты в отеле"""

        with sqlite3.connect(self.db_path) as conn:
            try:
                cursor = conn.cursor()
                cursor.execute("""
                delete from bookings_tb
                where id = ?
                """, (booking_id, ))
                conn.commit()
                return cursor.rowcount >= 1
            except sqlite3.Error:
                conn.rollback()
                raise


















