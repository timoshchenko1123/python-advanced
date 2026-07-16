from typing import List, Dict, Any

from flask import Blueprint, request, jsonify

from db.models.book import Book
from db.database import SessionLocal
from repositories.book_repo import BookRepository
from repositories.receiving_book_repo import ReceivingBookRepository
from repositories.student_repo import StudentRepository
from repositories.author_repo import AuthorRepository
from services.book_service import BookService
from exceptions import BookNotFoundError, AuthorNotFoundError


books_bp = Blueprint('books', __name__, url_prefix='/books')


class GetService:
    """Контекстный менеджер для получения сервиса"""

    def __enter__(self):
        self.db = SessionLocal()
        self.book_repo = BookRepository(self.db)
        self.r_b_repo = ReceivingBookRepository(self.db)
        self.student_repo = StudentRepository(self.db)
        self.author_repo = AuthorRepository(self.db)
        self.service = BookService(self.book_repo, self.r_b_repo, self.student_repo, self.author_repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()


@books_bp.route('/')
def get_books():
    with GetService() as service:
        books = service.get_books()
        if not books:
            return jsonify({"message": "Книги отсутствуют в бд"}), 200
        return jsonify([book.to_dict() for book in books]), 200

@books_bp.route('/add_book', methods=['POST'])
def add_book():
    data = request.get_json()
    if not data.get("name") or not data.get("count") or not data.get("release_date") or not data.get("author_id"):
        return jsonify({"message": "name, count, release_date, author_id - обязательные атрибуты книги"}), 400

    try:
        with GetService() as service:
            service.create_book(data["name"], data["count"], data["release_date"], data['author_id'])
            return jsonify({"message": "Книга успешно создана"}), 201
    except AuthorNotFoundError:
        return jsonify({"message": "Автор не найден"}), 404


@books_bp.route('/get_books_by_substring', methods=['GET'])
def get_books_by_substring():
    substring = request.args.get('substring', type=str)

    with GetService() as service:
        books = service.get_books_by_substring(substring)
        if not books:
            return jsonify({"message": "Книг с такой подстрокой в названии нет"}), 200
        return jsonify([book.to_dict() for book in books]), 200

@books_bp.route("/<int:book_id>", methods=['DELETE'])
def delete_book_by_id(book_id: int):
    try:
        with GetService() as service:
            service.delete_book(book_id)
            return jsonify({"message": "Книга успешно удалена"}), 200
    except BookNotFoundError:
        return jsonify({"message": "Книга не найдена"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500