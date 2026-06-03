import sqlite3

from config import DB_PATH

def main():
    with sqlite3.connect(DB_PATH) as conn:
        try:
            cursor = conn.cursor()
            cursor.execute("drop table if exists books_tb")
            cursor.execute("""
            create table books_tb (
                book_id integer primary key autoincrement,
                book_name text not null,
                book_author text not null,
                book_view_counter integer default 0)
            """)
            conn.commit()
        except sqlite3.Error:
            conn.rollback()
            raise


if __name__ == '__main__':
    main()