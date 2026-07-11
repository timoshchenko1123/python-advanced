from typing import List, Dict, Any

from flask import jsonify, request, Blueprint

from db.database import SessionLocal
from services.author_service import AuthorService
from repositories.author_repo import AuthorRepository


from exceptions import AuthorNotFoundError, BookNotFoundError


authors_bp = Blueprint('authors', __name__, url_prefix='/authors')


class GetService:

    def __enter__(self):
        self.db = SessionLocal()
        self.repo = AuthorRepository(self.db)
        self.service = AuthorService(self.repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()

@authors_bp.route("/", methods=['POST'])
def add_author():
    data = request.get_json()
    if not data:
        return jsonify({"message": "Тело запроса должно быть JSON"}), 400

    name = data.get("name")
    surname = data.get("surname")
    if not name or not surname:
        return jsonify({"message": "Имя и фамилия обязательны"}), 400

    with GetService() as service:
        try:
            author = service.add_author(name, surname)
            return jsonify(author.to_dict()), 201
        except Exception as e:
            return jsonify({"message": str(e)}), 500

@authors_bp.route("/<int:author_id>", methods=['GET'])
def get_author_by_id(author_id: int):
    with GetService() as service:
        try:
            author = service.get_author_by_id(author_id)
            return jsonify(author.to_dict())
        except AuthorNotFoundError:
            return jsonify({"message": "Автор не найден"}), 404

def get_all_author_books(author_id: int):
    with GetService() as service:
        try:
            author_books = service.get_all_author_books(author_id)
            return jsonify(author_books)
        except AuthorNotFoundError:
            return jsonify({"message": "Автор не найден"}), 404
        except BookNotFoundError:
            return jsonify({"message": "Книги не найдены"}), 404

@authors_bp.route('/get_number_of_remaining_books/<int:author_id>', methods=['GET'])
def get_number_of_remaining_books_by_author(author_id: int):
    with GetService() as service:
        try:
            author_books: List[Dict[str, Any]] = service.get_number_of_remaining_books_by_author(author_id)
            if not author_books:
                return jsonify({"message": "Книги не найдены"}), 200
            return jsonify(author_books)
        except AuthorNotFoundError:
            return jsonify({"message": "Автор не найден"}), 404

