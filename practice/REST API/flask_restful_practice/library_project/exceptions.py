class BookNotFoundError(Exception):
    pass

class DuplicateBookError(Exception):
    def __init__(self, book_name: str):
        self.book_name = book_name
        super().__init__(f'Книга {book_name} уже существует')