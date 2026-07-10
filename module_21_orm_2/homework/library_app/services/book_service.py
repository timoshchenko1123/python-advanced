from typing import List, Dict
from datetime import date

from db.models.book import Book
from repositories.books import BooksRepository


class BooksService:
    def __init__(self, repo: BooksRepository):
        self.repo = repo

    def create_book(self, data: Dict):
        release_date = date.fromisoformat(data['release_date'])

        self.repo.create_book(
            name=data['name'],
            count=data['count'],
            release_date=release_date,
            author_id=data['author_id']
        )

    def get_books(self) -> List[Book]:
        return self.repo.get_books()

    def get_book_by_id(self, book_id: int) -> Book:
        return self.repo.get_book_by_id(book_id)

    def get_books_by_substring(self, substring: str) -> List[Book]:
        return self.repo.get_books_by_substring(substring)

    def get_number_of_remaining_books_by_author(self, author_id: int) -> int:
        return self.repo.get_number_of_remaining_books_by_author(author_id)
