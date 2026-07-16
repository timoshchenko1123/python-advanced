from typing import List, Dict, Any

from flask import jsonify, request, Blueprint

from db.database import SessionLocal
from repositories.student_repo import StudentRepository
from repositories.author_repo import AuthorRepository
from services.author_service import AuthorService

from exceptions import AuthorNotFoundError, BookNotFoundError, StudentNotFoundError


authors_bp = Blueprint('authors', __name__, url_prefix='/authors')


class GetService:

    def __enter__(self):
        self.db = SessionLocal()
        self.author_repo = AuthorRepository(self.db)
        self.student_repo = StudentRepository(self.db)
        self.service = AuthorService(self.author_repo, self.student_repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()


@authors_bp.route("/", methods=['POST'])
def add_author():
    """Добавить нового автора"""

    data = request.get_json()
    if not data:
        return jsonify({"message": "Тело запроса должно быть JSON"}), 400
    if not data.get("name") or not data.get("surname"):
        return jsonify({"message": "Имя и фамилия обязательны"}), 400

    try:
        with GetService() as service:
            author = service.add_author(data.get("name"), data.get("surname"))
            return jsonify(author.to_dict()), 201
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@authors_bp.route("/", methods=["GET"])
def get_authors():
    """Получить все книги автора"""

    try:
        with GetService() as service:
            authors = service.get_authors()
            return jsonify([author.to_dict() for author in authors]), 200
    except AuthorNotFoundError:
        return jsonify({"message": "Авторы не созданы"}), 404


@authors_bp.route("/<int:author_id>", methods=['GET'])
def get_author_by_id(author_id: int):
    """Получить автора"""

    try:
        with GetService() as service:
            author = service.get_author_by_id(author_id)
            return jsonify(author.to_dict()), 200
    except AuthorNotFoundError:
        return jsonify({"message": "Автор не найден"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@authors_bp.route("/get_all_authors_books/<int:author_id>", methods=["GET"])
def get_all_author_books(author_id: int):
    """Получить все книги автора"""

    try:
        with GetService() as service:
            author_books = service.get_all_author_books(author_id)
            return jsonify([book.to_dict() for book in author_books]), 200
    except AuthorNotFoundError:
        return jsonify({"message": "Автор не найден"}), 404
    except BookNotFoundError:
        return jsonify({"message": "Книги не найдены"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@authors_bp.route('/get_not_receiving_author_books/<int:author_id>', methods=['GET'])
def get_not_receiving_author_books(author_id: int):
    """Получить количество оставшихся в библиотеке книг по автору"""

    try:
        with GetService() as service:
            not_receivng_author_books = service.get_not_receiving_author_books(author_id)
            return jsonify(not_receivng_author_books), 200
    except AuthorNotFoundError:
        return jsonify({"message": "Автор не найден"}), 404
    except BookNotFoundError:
        return jsonify({"message": "Книги не найдены"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500


