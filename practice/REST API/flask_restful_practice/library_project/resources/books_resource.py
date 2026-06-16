from flask import request
from flask_restful import Resource
from marshmallow import ValidationError

from config import DB_PATH
from repositories.books_repo import BooksRepository
from services.books_service import BooksService
from schemas import BookSchema


repo = BooksRepository(DB_PATH)
service = BooksService(repo)
book_schema = BookSchema()


class BookListResource(Resource):
    """Отвечает за /api/v1/books"""

    def get(self):
        return service.get_all_books(), 200

    def post(self):
        try:
            book_data = book_schema.load(request.get_json())

            service.add_book(book_name=book_data["book_name"], author_name=book_data["author_name"])
            return {
                "message": "Книга успешно создана"
            }, 201
        except ValidationError as e:
            return e.messages, 400

class BookResource(Resource):
    """Отвечает за /api/v1/books/<id: int>"""

    def get(self, book_id):
        return book_schema.dump(service.get_book_by_id(book_id=book_id)), 200

    def put(self, book_id):
        data = request.get_json()
        if not data:
            return {"message": "JSON body required"}, 400

        new_book_name = data.get("new_book_name")
        book = service.update_book_name(book_id=book_id, new_book_name=new_book_name)
        if book:
            return book, 200
        return {'message': "Книга не найдена"}, 404

    def delete(self, book_id):
        result = service.delete_book_by_id(book_id=book_id)
        if result is True:
            return {"message": "Книга успешно удалена"}, 200
        else:
            return {"message": "Книга не найдена"}, 404
