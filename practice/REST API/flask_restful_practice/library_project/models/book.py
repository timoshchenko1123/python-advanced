from dataclasses import dataclass


@dataclass()
class Book:
    book_id: int
    book_name: str
    author_name: str
    book_view_counter: int

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "book_name": self.book_name,
            "author_name": self.author_name,
            "book_view_counter": self.book_view_counter
        }