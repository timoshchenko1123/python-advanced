from typing import List, Dict, Any

from repositories.author_repo import AuthorRepository
from db.models.author import Author
from exceptions import AuthorNotFoundError, BookNotFoundError


class AuthorService:
    def __init__(self, repo: AuthorRepository):
        self.repo = repo


    def add_author(self, name: str, surname: str) -> Author:
        author_obj = Author(name=name, surname=surname)
        return self.repo.add_author(author_obj)


    def get_author_by_id(self, author_id: int) -> Author:
        author =  self.repo.get_author_by_id(author_id)
        if author is None:
            raise AuthorNotFoundError()
        return author

    def get_number_of_remaining_books_by_author(self, author_id: int) -> List[Dict[str, Any]]:
        author = self.repo.get_author_with_books(author_id)
        if author is None:
            raise AuthorNotFoundError()

        if not author.books:
            return []

        author_books = []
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
            author_books.append(result)

        return author_books


    def get_all_author_books(self, author_id: int) -> List[Book]:
        author = self.repo.get_author_by_id(author_id)


        if author is None:
            raise AuthorNotFoundError()


        author = self.repo.get_author_with_books_only(author_id)
        author_books = author.books
        
        if author_books is None:
            raise BookNotFoundError()

        return author_books