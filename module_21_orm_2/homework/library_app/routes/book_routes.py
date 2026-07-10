from typing import List, Dict, Any

from flask import Blueprint, request, jsonify

from db.models.book import Book
from db.database import SessionLocal
from repositories.books import BooksRepository
from services.books import BooksService

books_bp = Blueprint('books', __name__, url_prefix='/books')


class GetService:
    """Контекстный менеджер для получения сервиса"""

    def __enter__(self):
        self.db = SessionLocal()
        self.repo = BooksRepository(self.db)
        self.service = BooksService(self.repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()


def books_dicts_for_json(books: List[Book]) -> List[Dict[str, Any]]:
    """Вспомогательная функция, преобразует список объектов Books в список словарей для json"""

    return [
        {
            "id": book.id,
            "name": book.name,
            "count": book.count,
            "release_date": book.release_date,
            "author_id": book.author_id
        } for book in books]


@books_bp.route('/')
def get_books():
    with GetService() as service:
        books = service.get_books()
        if not books:
            return jsonify({"message": "Книги отсутствуют в бд"}), 200
        return jsonify(books_dicts_for_json(books)), 200

@books_bp.route('/add_book', methods=['POST'])
def add_book():
    with GetService() as service:
        data = request.get_json()
        service.create_book(data)
        return jsonify({"message": "Книга успешно создана"}), 201

@books_bp.route('/get_books_by_substring', methods=['GET'])
def get_books_by_substring():
    substring = request.args.get('substring', type=str)

    with GetService() as service:
        books = service.get_books_by_substring(substring)
        if not books:
            return jsonify({"message": "Книг с такой подстрокой в названии нет"}), 200
        return jsonify(books_dicts_for_json(books)), 200

@books_bp.route('/get_number_of_remaining_books_by_author/<int:author_id>', methods=['GET'])
def get_number_of_remaining_books_by_author(author_id: int):
    with GetService() as service:
        books_count = service.get_number_of_remaining_books_by_author(author_id)
        return jsonify({"count": books_count})

@books_bp.route("/<int:book_id>", methods=['GET'])
def delete_book_by_id(book_id: int):
    with GetService() as service:
        service.delete_book(book_id)