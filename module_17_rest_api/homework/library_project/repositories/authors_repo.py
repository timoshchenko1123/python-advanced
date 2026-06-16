import sqlite3


class AuthorsRepository:
    def __init__(self, db_path):
        self.db_path = db_path

    def _get_connection(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        connection.execute(
            "PRAGMA foreign_keys = ON"
        )
        return connection

    def exists_author_by_id(self, author_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()

            author_exists = cursor.execute("""
                SELECT 1
                FROM authors_tb
                WHERE author_id = ?
            """, (author_id,)).fetchone()

            return bool(author_exists)

    def get_author_by_id(self, author_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()

            return cursor.execute("""
                SELECT *
                FROM authors_tb
                WHERE author_id = ?
            """, (author_id,)).fetchone()

    def add_author(self, first_name, last_name):
        with self._get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO authors_tb (first_name, last_name)
                VALUES (?, ?)
            """, (first_name, last_name, ))

            connection.commit()

            return cursor.lastrowid

    def get_books_by_author_id(self, author_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()

            return cursor.execute("""
                SELECT *
                FROM books_tb
                WHERE author_id = ?
            """, (author_id,)).fetchall()

    def delete_author_by_id(self, author_id):
        with self._get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                DELETE FROM authors_tb
                WHERE author_id = ?
            """, (author_id,))

            connection.commit()