from marshmallow import Schema, fields, validates, ValidationError, post_load

from config import DB_PATH
from repositories.books_repo import BooksRepository
from services.books_service import BooksService
from models.book import Book

repo = BooksRepository(DB_PATH)
service = BooksService(repo)


class BookSchema(Schema):
    book_id = fields.Integer(dump_only=True)
    book_name = fields.String(required=True)
    author_name = fields.String(required=True)

    @validates('book_name')
    def validate_title(self, value, **kwargs):
        if len(value.strip()) < 2:
            raise ValidationError(
                "Название книги должно содержать минимум 2 символа"
            )

    # @post_load
    # def create_book(self, data, **kwargs):
    #     return Book(**data)

