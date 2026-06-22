from flask import request
from flask_restful import Resource

from config import DB_PATH
from repositories.books_repo import BooksRepository
from repositories.authors_repo import AuthorsRepository
from services.books_service import BooksService
from services.authors_service import AuthorsService
from schemas import CreateBookSchema, UpdateBookSchema, CreateAuthorSchema
from marshmallow import ValidationError


books_repo = BooksRepository(DB_PATH)
author_repo = AuthorsRepository(DB_PATH)

authors_service = AuthorsService(author_repo)

book_create_schema = CreateBookSchema()
book_update_schema = UpdateBookSchema()
author_schema = CreateAuthorSchema()


class BookListResource(Resource):
    """Отвечает за /api/v1/books"""

    def __init__(self):
        self.books_service = BooksService(books_repo, authors_service)

    def get(self):
        """
        Возвращает список всех книг
        ---
        tags:
          - books
        responses:
          200:
            description: список всех книг
            schema:
              type: array
              items:
                type: object
                properties:
                  book_id:
                    type: integer
                  book_name:
                    type: string
                  author_id:
                    type: integer
                  book_view_counter:
                    type: integer
        """

        return self.books_service.get_all_books(), 200

    def post(self):
        """
        Добавление новой книги
        ---
        tags:
          - books
        parameters:
          - in: body
            name: body
            required: true
            schema:
              type: object
              required:
                - book_name
                - author_id
              properties:
                book_name:
                  type: string
                  example: "Clean Code"
                author_id:
                  type: integer
                  example: 3
        responses:
          200:
            description: Книга успешно создана
          400:
            description: Ошибка при создании книги

        """
        try:
            book_data = book_create_schema.load(request.get_json())

            self.books_service.add_book(book_name=book_data["book_name"], author_id=book_data["author_id"])
            return {
                "message": "Книга успешно создана"
            }, 201
        except ValidationError as e:
            return e.messages, 400

class BookResource(Resource):
    """Отвечает за /api/v1/books/<id: int>"""

    def __init__(self):
        self.books_service = BooksService(books_repo, authors_service)

    def get(self, book_id):
        """
        Возвращает данные конкректной книги по id
        ---
        tags:
          - books
        parameters:
          - name: book_id
            in: path
            type: integer
            required: true
        responses:
          200:
            description: Возвращает данные книги по id
            schema:
              type: object
              properties:
                book_id:
                  type: integer
                book_name:
                  type: string
                author_id:
                  type: integer
                book_view_counter:
                  type: integer
        """

        return self.books_service.get_book_by_id(book_id), 200

    def put(self, book_id):
        try:
            new_book_data = book_update_schema.load(
                request.get_json()
            )

            book = self.books_service.update_book_data(
                book_id=book_id,
                author_id=new_book_data["author_id"],
                new_author_id=new_book_data["new_author_id"],
                new_book_name=new_book_data["new_book_name"]
            )

            return book, 200

        except ValidationError as e:
            return e.messages, 400

    def delete(self, book_id):
        result = self.books_service.delete_book_by_id(book_id=book_id)
        if result is True:
            return {"message": "Книга успешно удалена"}, 200
        else:
            return {"message": "Книга не найдена"}, 404


class AuthorResource(Resource):
    """Отвечает за /api/v1/authors/<author_id>, немного другой подход с инициализацией сервиса внутри конструктора ресурса"""

    def __init__(self):
        self.authors_service = AuthorsService(author_repo)

    def get(self, author_id):
        """Получить все книги автора"""

        books = self.authors_service.get_books_by_author_id(author_id)
        return books, 200

    def delete(self, author_id):
        """Удалить автора и все его книги"""

        self.authors_service.delete_author_by_id(author_id)
        return {
            "message": "Автор успешно удален"
        }, 200

class AuthorListResource(Resource):
    """Отвечает за /api/v1/authors"""

    def __init__(self):
        self.authors_service = AuthorsService(author_repo)

    def post(self):
        """Создать автора"""

        try:
            author_data = author_schema.load(request.get_json())
            author = self.authors_service.add_author(first_name=author_data["first_name"], last_name=author_data["last_name"])

            return author, 201
        except ValidationError as e:
            return e.messages, 400