from datetime import date
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from db.models.book import Book


class BooksRepository:
    def __init__(self, session: Session):
        self.session = session

    def create_book(self, name: str, count: int, release_date: date, author_id: int) -> Book:
        book = Book(
            name=name,
            count=count,
            release_date=release_date,
            author_id=author_id
        )
        self.session.add(book)
        return book

    def get_books(self) -> Sequence[Book]:
        return self.session.scalars(select(Book)).all()

    def get_book_by_id(self, book_id: int) -> Book | None:
        return self.session.get(Book, book_id)

    def get_books_by_substring(self, substring: str) -> Sequence[Book]:
        return self.session.scalars(select(Book).where(Book.name.ilike(f'%{substring}%'))).all()

    def get_number_of_remaining_books_by_author(self, author_id: int) -> int:
        book_count = self.session.scalars(select(Book.count).where(Book.author_id == author_id)).first()
        if book_count is None:
            return 0
        return book_count


