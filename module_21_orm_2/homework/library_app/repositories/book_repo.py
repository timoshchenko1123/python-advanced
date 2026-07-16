from datetime import date
from typing import List

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from db.models.book import Book
from db.models.receiving_book import ReceivingBook


class BookRepository:
    def __init__(self, session: Session):
        self.session = session

    def create_book(self, name: str, count: int, release_date: date, author_id: int) -> Book:
        """Создать книгу"""

        book = Book(
            name=name,
            count=count,
            release_date=release_date,
            author_id=author_id
        )
        self.session.add(book)
        return book


    def get_books(self) -> List[Book] | None:
        """Получить все книги"""

        return self.session.scalars(select(Book)).all()


    def get_book_by_id(self, book_id: int) -> Book | None:
        """Получить книгу"""

        return self.session.get(Book, book_id)


    def get_books_by_substring(self, substring: str) -> List[Book]:
        """Получить книгу по подстроке"""

        return self.session.scalars(select(Book).where(Book.name.ilike(f'%{substring}%'))).all()


    def delete_book(self, book: Book):
        """Удалить книгу"""

        self.session.delete(book)
        

    



