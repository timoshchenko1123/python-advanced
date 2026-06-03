from typing import Any, Dict
import logging

from models.book import Book


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('errors_library_service')


class BooksService:
    def __init__(self, repo):
        self.books_repo = repo

    def add_book(self, book_name: str, book_author: str) -> Dict[Any, Any]:
        try:
            self.books_repo.add_book(book_name.lower().strip(), book_author.lower().strip())
        except Exception as e:
            logger.error(f'ошибка при добавлении новой книги: {e}')
            raise

    def get_all_books(self):
        try:
            rows = self.books_repo.get_all_books()
            if not rows:
                return []

            for row in rows:
                self.books_repo.increment_the_book_counter(book_id=row[0])
            return [Book(id=r[0], name=r[1], author=r[2], book_view_counter=r[3]) for r in rows]
        except Exception as e:
            logger.error(f'ошибка при получении всех книг: {e}')
            raise

    def get_book_by_name(self, book_name: str):
        try:
            result = self.books_repo.get_book_by_name(book_name.lower().strip())
            if not result:
                return None

            self.books_repo.increment_the_book_counter(book_id=result[0])
            return Book(id=result[0], name=result[1], author=result[2], book_view_counter=result[3])
        except Exception as e:
            logger.error(f'ошибка при получении книги по имени: {e}')
            raise

    def get_all_books_by_the_author(self, author_name: str):
        try:
            rows = self.books_repo.get_all_books_by_the_author(author_name=author_name.lower().strip())
            if not rows:
                return []

            for row in rows:
                self.books_repo.increment_the_book_counter(book_id=row[0])
            return [Book(id=r[0], name=r[1], author=r[2], book_view_counter=r[3]) for r in rows]
        except Exception as e:
            logger.error(f'ошибка при получении книг по автору: {e}')
            raise