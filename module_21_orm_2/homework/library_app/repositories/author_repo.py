from typing import List

from sqlalchemy import select
from sqlalchemy.orm import selectinload
from db.database import SessionLocal

from db.models.author import Author
from db.models.book import Book


class AuthorRepository:
    def __init__(self, session: SessionLocal):
        self.session = session

    def get_author_by_id(self, author_id: int) -> Author | None:
        return self.session.get(Author, author_id)

    def get_author_with_books(self, author_id: int) -> Author | None:
        return self.session.scalar(
            select(Author)
            .where(Author.author_id == author_id)
            .options(
                selectinload(Author.books)
                .selectinload(Book.receiving_books)
            )
        )

    def add_author(self, author_obj) -> Author:
        self.session.add(author_obj)
        self.session.flush()
        return author_obj

    def get_author_with_books_only(self, author_id: int) -> List[Book]: 
        return self.session.scalar(
            select(Author)
            .where(Author.author_id==author_id)
            .options(selectinload(Author.books))
        )