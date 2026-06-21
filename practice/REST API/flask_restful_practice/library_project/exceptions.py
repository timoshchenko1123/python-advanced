class BookNotFoundError(Exception):
    pass

class DuplicateBookError(Exception):
    def __init__(self, book_name: str):
        self.book_name = book_name
        super().__init__(f'Книга {book_name} уже существует')

class AuthorNotFoundError(Exception):
    def __init__(self, author_id: str):
        self.author_id = author_id
        super().__init__(f"Автора c id: {author_id} - не существует")