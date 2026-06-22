from typing import Any, Dict
import logging

from models.book import Book
from exceptions import BookNotFoundError, DuplicateBookError


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('errors_library_service')


class BooksService:
    def __init__(self, repo, authors_service):
        self.books_repo = repo
        self.authors_service = authors_service

    def _row_to_dict(self, row):
        return {
            "book_id": row["book_id"],
            "book_name": row["book_name"],
            "author_id": row["author_id"],
            "book_view_counter": row["book_view_counter"]
        }

    def add_book(self, book_name: str, author_id: int) -> Dict[Any, Any]:
        existing_book = self.books_repo.get_book_by_name(book_name=book_name.lower().strip())
        if existing_book:
            raise DuplicateBookError(book_name=book_name)

        try:
            self.authors_service.exists_author_by_id(author_id)
            self.books_repo.add_book(book_name.lower().strip(), author_id)
        except Exception as e:
            logger.error(f'ошибка при добавлении новой книги: {e}')
            raise

    def get_all_books(self):
        try:
            rows = self.books_repo.get_all_books()
            if not rows:
                raise BookNotFoundError()

            for row in rows:
                self.books_repo.increment_the_book_counter(book_id=row["book_id"])
            return [self._row_to_dict(row) for row in rows]
        except Exception as e:
            logger.error(f'ошибка при получении всех книг: {e}')
            raise

    def get_book_by_name(self, book_name: str):
        try:
            result = self.books_repo.get_book_by_name(book_name.lower().strip())
            if not result:
                raise BookNotFoundError()

            self.books_repo.increment_the_book_counter(book_id=result["book_id"])
            return self._row_to_dict(result)
        except Exception as e:
            logger.error(f'ошибка при получении книги по имени: {e}')
            raise

    def get_book_by_id(self, book_id: int):
        try:
            result = self.books_repo.get_book_by_id(book_id=book_id)
            if not result:
                raise BookNotFoundError()

            self.books_repo.increment_the_book_counter(book_id=result["book_id"])
            return self._row_to_dict(result)
        except Exception as e:
            logger.error(f'ошибка при получении книги по id: {e}')
            raise

    def get_all_books_by_the_author(self, author_name: str):
        try:
            rows = self.books_repo.get_all_books_by_the_author(author_name=author_name.lower().strip())
            if not rows:
                raise BookNotFoundError()

            for row in rows:
                self.books_repo.increment_the_book_counter(book_id=row["book_id"])
            return [self._row_to_dict(row) for row in rows]
        except Exception as e:
            logger.error(f'ошибка при получении книг по автору: {e}')
            raise

    def update_book_name(self, book_id: int, new_book_name: str):
        try:
            result = self.books_repo.get_book_by_id(book_id=book_id)
            if not result:
                raise BookNotFoundError()

            self.books_repo.update_book_name_by_id(book_id=book_id, new_book_name=new_book_name.lower().strip())
            result = self.books_repo.get_book_by_id(book_id=book_id)
            return self._row_to_dict(result)
        except Exception as e:
            logger.error(f'ошибка при обновлении названия книги: {e}')
            raise

    def update_book_data(self, book_id: int, author_id: int, new_author_id: int, new_book_name: str):
        try:
            result = self.books_repo.get_book_by_id(book_id=book_id)
            if not result:
                raise BookNotFoundError()

            self.authors_service.exists_author_by_id(author_id=author_id)

            self.books_repo.update_book_data(
                book_id=book_id,
                new_book_name=new_book_name.lower().strip(),
                new_author_id=new_author_id
            )
            result = self.books_repo.get_book_by_id(book_id=book_id)
            return self._row_to_dict(result)
        except Exception as e:
            logger.error(f'ошибка при обновлении названия книги: {e}')
            raise

    def delete_book_by_id(self, book_id: int):
        try:
            result = self.books_repo.delete_book_by_id(book_id=book_id)
            return result
        except Exception as e:
            logger.error(f'ошибка при удалении книги по id: {e}')
            raise