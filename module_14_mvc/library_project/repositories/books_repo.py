import sqlite3


class BooksRepository:
    def __init__(self, db_path):
        self.db_path = db_path

    def get_book_by_id(self, book_id):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            book = cursor.execute("select * from books_tb where book_id = ?", (book_id,)).fetchone()
            return book

    def get_book_by_name(self, book_name):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            book = cursor.execute("select * from books_tb where book_name = ?", (book_name,)).fetchone()
            return book

    def get_all_books(self):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            books = cursor.execute("select * from books_tb").fetchall()
            return books

    def add_book(self, book_name, book_author):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                insert into books_tb (book_name, book_author)
                    values (?, ?)
                """, (book_name, book_author,))
                connection.commit()
            except sqlite3.Error:
                connection.rollback()
                raise

    def get_all_books_by_the_author(self, author_name):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            books = cursor.execute("select * from books_tb where book_author = ?", (author_name,)).fetchall()
            return books

    def delete_book_by_id(self, book_id):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.cursor()
            try:
                cursor.execute("delete from books_tb where book_id = ?", (book_id,))
                connection.commit()
            except sqlite3.Error:
                connection.rollback()
                raise

            return cursor.rowcount > 0

    def increment_the_book_counter(self, book_id):
        with sqlite3.connect(self.db_path) as connection:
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






