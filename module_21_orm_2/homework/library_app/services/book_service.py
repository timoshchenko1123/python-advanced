from typing import List, Dict
from datetime import datetime, date

from db.models.book import Book
from db.models.receiving_book import ReceivingBook
from repositories.book_repo import BookRepository
from repositories.student_repo import StudentRepository
from repositories.receiving_book_repo import ReceivingBookRepository
from repositories.author_repo import AuthorRepository
from exceptions import BookNotFoundError, StudentNotFoundError, ReceivingBookNotFoundError, AuthorNotFoundError


class BookService:
    def __init__(self, book_repo: BookRepository, rb_repo: ReceivingBookRepository, student_repo: StudentRepository, author_repo: AuthorRepository):
        self.book_repo = book_repo
        self.rb_repo = rb_repo
        self.student_repo = student_repo
        self.author_repo = author_repo


    def create_book(self, name: str, count: int, release_date: str, author_id: int):
        """Создать книгу"""

        release_date = date.fromisoformat(release_date)
        if not self.author_repo.get_author_by_id(author_id):
            raise AuthorNotFoundError()
            
        self.book_repo.create_book(
            name=name,
            count=count,
            release_date=release_date,
            author_id=author_id
        )


    def get_books(self) -> List[Book]:
        """Получить все книги"""

        return self.book_repo.get_books()


    def get_book_by_id(self, book_id: int) -> Book:
        """Получить книгу"""

        return self.book_repo.get_book_by_id(book_id)


    def get_books_by_substring(self, substring: str) -> List[Book]:
        """Получить книгу по подстроке"""

        return self.book_repo.get_books_by_substring(substring)


    def delete_book(self, book_id: int):
        """Удалить книгу"""

        book = self.book_repo.get_book_by_id(book_id)
        if not book:
            raise BookNotFoundError()

        self.book_repo.delete_book(book)


