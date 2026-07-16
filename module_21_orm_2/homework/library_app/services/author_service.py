from typing import List, Dict, Any

from repositories.student_repo import StudentRepository
from repositories.author_repo import AuthorRepository
from db.models.author import Author
from db.models.book import Book
from exceptions import AuthorNotFoundError, BookNotFoundError, StudentNotFoundError


class AuthorService:
    def __init__(self, author_repo: AuthorRepository, student_repo: StudentRepository):
        self.author_repo = author_repo
        self.student_repo = student_repo

    def add_author(self, name: str, surname: str) -> Author:
        """Добавить автора"""

        author_obj = Author(name=name, surname=surname)
        return self.author_repo.add_author(author_obj)

    def get_author_by_id(self, author_id: int) -> Author:
        """Получить автора по id"""

        author =  self.author_repo.get_author_by_id(author_id)
        if author is None:
            raise AuthorNotFoundError()
        return author

    def get_authors(self) -> List[Author | None]:
        """Получить всех авторов"""

        authors = self.author_repo.get_authors()
        if not authors:
            raise AuthorNotFoundError
        return authors


    def get_not_receiving_author_books(self, author_id: int) -> List[Dict[str, Any]]:
        """Получить не выданные книги автора"""

        author = self.author_repo.get_author_with_books_and_receiving(author_id)
        if author is None:
            raise AuthorNotFoundError()

        if not author.books:
            raise BookNotFoundError()

        not_receivng_author_books = []
        for book in author.books:
            count = book.count
            active = 0
            for receiving_book in book.receiving_books:
                if receiving_book.date_of_return is None:
                    active += 1
            result = {
                "book_title": book.name,
                "remained": count - active
            }
            not_receivng_author_books.append(result)

        return not_receivng_author_books

    def get_all_author_books(self, author_id: int) -> List[Book]:
        """Получить все книги автора"""

        author = self.author_repo.get_author_by_id(author_id)
        if author is None:
            raise AuthorNotFoundError()

        author = self.author_repo.get_author_with_books_only(author_id)
        author_books = author.books
        if author_books is None:
            raise BookNotFoundError()

        return author_books
