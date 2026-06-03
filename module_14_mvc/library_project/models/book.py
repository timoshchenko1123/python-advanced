from dataclasses import dataclass


@dataclass()
class Book:
    id: int
    name: str
    author: str
    book_view_counter: int