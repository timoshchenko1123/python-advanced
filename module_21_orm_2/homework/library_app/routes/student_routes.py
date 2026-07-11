from typing import List, Dict, Any

from flask import Blueprint, jsonify, request

from db.database import SessionLocal
from services.student_service import StudentService
from repositories.student_repo import StudentRepository
from db.models.student import Student


students_bp = Blueprint('students', __name__, url_prefix='/students')


class GetService:
    """Контекстный менеджер для получения сервиса"""

    def __enter__(self):
        self.db = SessionLocal()
        self.repo = StudentRepository(self.db)
        self.service = StudentService(self.repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()


def students_dicts_for_json(students: List[Student]) -> List[Dict[str, Any]]:
    """Вспомогательная функция, преобразует список объектов Student в список словарей для json"""

    return [
        {
        "id": student.id,
        "name": student.name,
        "surname": student.surname,
        "phone": student.phone,
        "email": student.email,
        "average_score": student.average_score,
        "scholarship": student.scholarship
    } for student in students]


@students_bp.route('/', methods=['POST'])
def add_student():
    with GetService() as service:
        data = request.get_json()
        service.create_student(data)
        return jsonify({"message": "пользователь успешно добавлен"}), 201

@students_bp.route('/', methods=['GET'])
def get_students():
    with GetService() as service:
        students = service.get_students()
        if not students:
            return jsonify({"message": "студенты отсутствуют"}), 200
        return jsonify(students_dicts_for_json(students)), 200

@students_bp.route('/scholarship', methods=['GET'])
def get_scholarship_students():
    """Получение всех пользователей со стипендий"""

    with GetService() as service:
        scholarship_students = service.get_scholarship_students()
        if not scholarship_students:
            return jsonify({"message": "студенты со стипендией отсутствуют"}), 200
        return jsonify(students_dicts_for_json(scholarship_students)), 200

@students_bp.route('/get_by_score', methods=['GET'])
def get_students_with_a_score_above_the_given():
    """Получение всех студентов со средним баллом выше заданного"""

    min_average_score = request.args.get('min_average_score', type=int)

    with GetService() as service:
        students = service.get_students_with_a_score_above_the_given(min_average_score)
        if not students:
            return jsonify({"message": f"студенты с баллом выше {min_average_score} отсутствуют"}), 200
        return jsonify(students_dicts_for_json(students)), 200

@students_bp.route('/debtors', methods=['GET'])
def get_debtors_with_min_14():
    """Получение всех должников книг от заданного кол-ва дней"""

    with GetService() as service:
        debtors = service.get_debtors()
        if not debtors:
            return jsonify({"message": "должников по книгам от 14 дней нет"}), 200
        return jsonify(students_dicts_for_json(debtors)), 200
















