from typing import List

from sqlalchemy import select
from sqlalchemy.orm import selectinload
from db.database import SessionLocal

from db.models.author import Author
from db.models.book import Book
from db.models.receiving_book import ReceivingBook


class AuthorRepository:
    def __init__(self, session: SessionLocal):
        self.session = session

    def add_author(self, author_obj) -> Author:
        self.session.add(author_obj)
        self.session.flush()
        return author_obj

    def get_authors(self) -> List[Author | None]:
        return self.session.scalars(
            select(Author)
            .options(
                selectinload(Author.books)
            )
            ).all()

    def get_author_by_id(self, author_id: int) -> Author | None:
        return self.session.get(Author, author_id)

    def get_author_with_books_only(self, author_id: int) -> List[Book]: 
        """Получить автора с подгруженными книгами по id"""

        return self.session.scalar(
            select(Author)
            .where(Author.id == author_id)
            .options(selectinload(Author.books))
        )

    def get_author_with_books_and_receiving(self, author_id: int) -> Author | None:
        return self.session.scalar(
            select(Author)
            .where(Author.id == author_id)
            .options(
                selectinload(Author.books)
                .selectinload(Book.receiving_books)
            )
        )

