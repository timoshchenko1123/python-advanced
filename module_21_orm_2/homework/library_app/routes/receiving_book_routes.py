from flask import Blueprint, request, jsonify

from db.database import SessionLocal
from repositories.receiving_books import ReceivingBooksRepository
from services.receiving_books import ReceivingBooksService


receiving_books_bp = Blueprint('receiving_books', __name__, url_prefix='/receiving_books')


class GetService:
    def __enter__(self):
        self.db = SessionLocal()
        self.repo = ReceivingBooksRepository(self.db)
        self.service = ReceivingBooksService(self.repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()


@receiving_books_bp.route('/give_book_to_student', methods=['POST'])
def give_book_to_student():
    data = request.get_json()
    if "book_id" not in data or "student_id" not in data:
        return jsonify({"message": "необходимо передать book_id и student_id"}), 400

    with GetService() as service:
        service.give_book_to_student(data)
        return jsonify({"message": "книга выдана студенту"}), 200

@receiving_books_bp.route('/take_book_to_library', methods=['POST'])
def take_book_to_library():
    data = request.get_json()
    if "book_id" not in data or "student_id" not in data:
        return jsonify({"message": "необходимо передать book_id и student_id"}), 400

    with GetService() as service:
        if service.take_book_to_library(data) is False:
            return jsonify({"message": "Книга с таким id не выдавалась такому студенту"}), 200
        return jsonify({"message": "книга успешно сдана в библиотеку"}), 200
