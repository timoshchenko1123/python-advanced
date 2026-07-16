from sqlite3 import IntegrityError
from typing import List, Dict, Any

from flask import Blueprint, jsonify, request
from sqlalchemy import exc

from db.database import SessionLocal
from services.student_service import StudentService
from repositories.book_repo import BookRepository
from repositories.receiving_book_repo import ReceivingBookRepository
from repositories.student_repo import StudentRepository
from repositories.author_repo import AuthorRepository
from db.models.student import Student
from exceptions import StudentNotFoundError, AuthorNotFoundError, ReceivingBookNotFoundError

students_bp = Blueprint('students', __name__, url_prefix='/students')


class GetService:
    """Контекстный менеджер для получения сервиса"""

    def __enter__(self):
        self.db = SessionLocal()
        self.book_repo = BookRepository(self.db)
        self.r_b_repo = ReceivingBookRepository(self.db)
        self.student_repo = StudentRepository(self.db)
        self.author_repo = AuthorRepository(self.db)
        self.service = StudentService(self.book_repo, self.r_b_repo, self.student_repo, self.author_repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()


@students_bp.route('/', methods=['POST'])
def add_student():
    """Добавление нового студента"""

    try:
        with GetService() as service:
            data = request.get_json()
            if not data.get("name") or not data.get("surname") or not data.get("phone") or not data.get("email") or not data.get("average_score") or not "scholarship" in data:
                return jsonify({"message": "name, surname, phone, email, average_score, scholarship - обязательные атрибуты студента"})
            new_student = service.create_student(data["name"], data["surname"], data["phone"], data["email"], data["average_score"], data["scholarship"])
            return jsonify({
                "message": "пользователь успешно добавлен",
                "данные нового студента": new_student.to_dict()
            }), 201
    except exc.IntegrityError as e:
        return jsonify({"message": str(e.orig)}), 400


@students_bp.route('/', methods=['GET'])
def get_students():
    """Получение всех студентов"""
    
    try:
        with GetService() as service:
            students = service.get_students()
            return jsonify([student.to_dict() for student in students]), 200
    except StudentNotFoundError:
        return jsonify({"message": "студенты отсутствуют"}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@students_bp.route('/scholarship', methods=['GET'])
def get_scholarship_students():
    """Получение всех пользователей со стипендий"""

    with GetService() as service:
        scholarship_students = service.get_scholarship_students()
        if not scholarship_students:
            return jsonify({"message": "студенты со стипендией отсутствуют"}), 200
        return jsonify([ss_student.to_dict() for ss_student in scholarship_students]), 200


@students_bp.route('/get_by_score', methods=['GET'])
def get_students_with_a_score_above_the_given():
    """Получение всех студентов со средним баллом выше заданного"""

    min_average_score = request.args.get('min_average_score', type=int)

    with GetService() as service:
        students = service.get_students_by_min_score(min_average_score)
        if not students:
            return jsonify({"message": f"студенты с баллом выше {min_average_score} отсутствуют"}), 200
        return jsonify([student.to_dict() for student in students]), 200


@students_bp.route('/debtors', methods=['GET'])
def get_debtors_with_min_14():
    """Получение всех должников книг от заданного кол-ва дней"""

    with GetService() as service:
        debtors = service.get_debtors()
        if not debtors:
            return jsonify({"message": "должников по книгам от 14 дней нет"}), 200
        return jsonify([debtor.to_dict() for debtor in debtors]), 200


@students_bp.route("/get_other_books_by_a_readable_author/<int:student_id>")
def get_other_books_by_a_readable_author(student_id: int): 
    """Получить список книг, которые студент не читал, при этом другие книги этого автора студент уже брал"""

    try:
        with GetService() as service:
            other_books = service.get_other_books_by_a_readable_author(student_id)
            if not other_books:
                return jsonify({"message": "Других книг читаемых авторов нет"}), 200
            return jsonify([book.to_dict() for book in other_books]), 200
    except StudentNotFoundError:
        return jsonify({"message": "Студент не найден"}), 404
    except ReceivingBookNotFoundError:
        return jsonify({"message": "Студенту не выдавались книги"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@students_bp.route("/get_top_10_students_who_read_the_most_in_this_year", methods=["GET"])
def get_top_10_students_who_read_the_most_in_this_year():
    """Получить топ 10 читающих студентов в этом году"""

    try:
        with GetService() as service:
            top_students = service.get_top_10_students_who_read_the_most_in_this_year()

        if not top_students:
            return jsonify({"message": "Студенты не читали в этом году"}), 200
        return jsonify([student.to_dict() for student in top_students])
    except StudentNotFoundError:
        return jsonify({"message": "Студенты не найдены"}), 404
    except ReceivingBookNotFoundError:
        return jsonify({"message": "Студентам не выдавались книги"}), 404


@students_bp.route("/add_students_by_csv", methods=["POST"])
def create_students_by_csv():
    """Массовое создание студентов по данным из csv-файла"""

    uploaded_file = request.files.get("file")
    if uploaded_file is None or uploaded_file.filename == "":
        return jsonify({"message": "Передайте CSV-файл в поле file"}), 400
    elif not uploaded_file.filename.lower().endswith(".csv"):
        return jsonify({"message": "Файл должен быть в формате CSV"}), 400

    try:
        with GetService() as service:
            created_count = service.import_students_from_csv(uploaded_file.stream)

        return jsonify({
            "message": "Студенты успешно импортированы",
            "created_count": created_count,
        }), 201
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    except IntegrityError as e:
        return jsonify({"message": str(e.orig)}), 400










