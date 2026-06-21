import sqlite3


class BooksRepository:
    def __init__(self, db_path):
        self.db_path = db_path

    def _get_connection(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        connection.execute(
            "PRAGMA foreign_keys = ON"
        )
        return connection

    def get_book_by_id(self, book_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            book = cursor.execute("select * from books_tb where book_id = ?", (book_id,)).fetchone()
            return book

    def get_book_by_name(self, book_name):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            book = cursor.execute("select * from books_tb where book_name = ?", (book_name,)).fetchone()
            return book

    def get_all_books(self):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            books = cursor.execute("select * from books_tb").fetchall()
            return books

    def add_book(self, book_name, author_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                insert into books_tb (book_name, author_id)
                    values (?, ?)
                """, (book_name, author_id,))
                connection.commit()
            except sqlite3.Error:
                connection.rollback()
                raise

    def update_book_name_by_id(self, book_id, new_book_name):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                update books_tb
                    set book_name = ?
                    where book_id = ?
                """, (new_book_name, book_id,))
                connection.commit()
            except sqlite3.Error:
                connection.rollback()
                raise

    def update_book_data(self, book_id, new_book_name, new_author_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE books_tb
                SET
                    book_name = ?,
                    author_id = ?
                WHERE book_id = ?
            """, (
                new_book_name,
                new_author_id,
                book_id
            ))

            connection.commit()

    def get_all_books_by_the_author(self, author_name):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            books = cursor.execute("select * from books_tb where book_author = ?", (author_name,)).fetchall()
            return books

    def delete_book_by_id(self, book_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            try:
                cursor.execute("delete from books_tb where book_id = ?", (book_id,))
                connection.commit()
            except sqlite3.Error:
                connection.rollback()
                raise

            return cursor.rowcount > 0

    def increment_the_book_counter(self, book_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                update books_tb
                    set book_view_counter = book_view_counter + 1
                    where book_id = ?
                """, (book_id,))
                connection.commit()
            except sqlite3.Error:
                connection.rollback()
                raise






