import sqlite3

from config import DB_PATH

def main():
    with sqlite3.connect(DB_PATH) as conn:
        try:
            cursor = conn.cursor()
            cursor.execute("drop table if exists rooms_tb")
            cursor.execute("drop table if exists bookings_tb")

            cursor.execute("""
            create table rooms_tb (
                room_id integer primary key autoincrement,
                room_floor integer not null,
                room_beds integer default 1,
                guest_num integer default 1,
                price integer not null)
            """)

            cursor.execute("""
            create table bookings_tb (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id    INTEGER NOT NULL,
                first_name TEXT NOT NULL,
                last_name  TEXT NOT NULL,
                check_in   INTEGER NOT NULL,  -- формат 20210308
                check_out  INTEGER NOT NULL,
                FOREIGN KEY (room_id) REFERENCES rooms_tb(room_id)
            );
                        """)

            conn.commit()
        except sqlite3.Error:
            conn.rollback()
            raise





if __name__ == '__main__':
    main()