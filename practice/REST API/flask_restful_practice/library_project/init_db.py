import sqlite3

from config import DB_PATH

def main():
    with sqlite3.connect(DB_PATH) as conn:
        try:
            conn.execute("PRAGMA FOREIGN_KEYS = ON")

            cursor = conn.cursor()
            cursor.execute("drop table if exists books_tb")
            cursor.execute("drop table if exists authors_tb")

            cursor.execute("""
            create table authors_tb (
                author_id integer primary key autoincrement,
                first_name text not null,
                last_name text not null,
                middle_name text
                )
            """)

            cursor.execute("""
            create table books_tb (
                book_id integer primary key autoincrement,
                book_name text not null,
                author_id integer not null,
                book_view_counter integer default 0,
                foreign key (author_id) references authors_tb (author_id) on delete cascade
                )
            """)
            conn.commit()
        except sqlite3.Error:
            conn.rollback()
            raise


if __name__ == '__main__':
    main()