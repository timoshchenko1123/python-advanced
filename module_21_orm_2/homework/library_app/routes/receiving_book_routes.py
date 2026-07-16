from flask import Blueprint, request, jsonify

from db.database import SessionLocal
from repositories.receiving_book_repo import ReceivingBookRepository
from repositories.student_repo import StudentRepository
from repositories.book_repo import BookRepository
from services.receiving_book_service import ReceivingBookService
from exceptions import BookNotFoundError, StudentNotFoundError, ReceivingBookNotFoundError, BookAlreadyIssuedError, BookIsOverError, StudentWithThisScoreNotFoundError


receiving_books_bp = Blueprint('receiving_books', __name__, url_prefix='/receiving_books')


class GetService:
    """Контекстный менеджер для получения сервиса выдачи книг"""

    def __enter__(self):
        self.db = SessionLocal()
        self.r_b_repo = ReceivingBookRepository(self.db)
        self.student_repo = StudentRepository(self.db)
        self.book_repo = BookRepository(self.db)
        self.service = ReceivingBookService(self.r_b_repo, self.student_repo, self.book_repo)
        return self.service

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        else:
            self.db.commit()
        self.db.close()

@receiving_books_bp.route("/", methods=["GET"])
def get_all_receivings():
    """Получить все выдачи книг"""

    try:
        with GetService() as service:
            receivings = service.get_all_receivings()
            return jsonify([receiving.to_dict() for receiving in receivings]), 200
    except ReceivingBookNotFoundError:
        return jsonify({"message": "Выдачи книг отсутствуют в бд"})
    except Exception as e:
            return jsonify({"message": str(e)}), 500

@receiving_books_bp.route('/give_book_to_student', methods=['POST'])
def give_book_to_student():
    """Выдать книгу студенту по book_id и student_id из тела запроса"""

    data = request.get_json()
    if not data.get("book_id") or not data.get("student_id"):
        return jsonify({"message": "необходимо передать book_id и student_id"}), 400
        
    try:
        with GetService() as service:
            receiving_book = service.give_book_to_student(data["book_id"], data["student_id"])
            return jsonify({
                "message": "книга выдана студенту",
                "данные выдачи": receiving_book.to_dict()
                }), 201
    except BookNotFoundError:
        return jsonify({"message": "Книга не найдена"}), 404
    except StudentNotFoundError:
        return jsonify({"message": "Студент не найден"}), 404
    except BookAlreadyIssuedError:
        return jsonify({"message": "Выдача активна"}), 409
    # except Exception as e:
    #     return jsonify({"message": str(e)}), 500
    

@receiving_books_bp.route('/take_book_to_library', methods=['POST'])
def take_book_to_library():
    """Принять книгу обратно в библиотеку по book_id и student_id из тела запроса"""

    data = request.get_json()
    if not data.get("book_id") or not data.get("student_id"):
        return jsonify({"message": "необходимо передать book_id и student_id"}), 400

    try:
        with GetService() as service:
            if service.take_book_to_library(data["book_id"], data["student_id"]) is False:
                return jsonify({"message": "книга уже сдана"}), 200
            return jsonify({"message": "книга успешно сдана в библиотеку"}), 200
    except ReceivingBookNotFoundError:
        return jsonify({"message": "Выдача книги не найдена"}), 404
    except BookIsOverError:
        return jsonify({"message": "Книга закончилась"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@receiving_books_bp.route('/avg_count_books_receiving_in_month', methods=['GET'])
def get_avg_count_books_receiving_in_month():
    """Получить среднее количество книг, которые студенты брали в этом месяце"""

    try:
        with GetService() as service:
            avg_count = service.get_avg_count_books_receiving_in_month()
            return jsonify({"avg_count_books": avg_count}), 200
    except StudentNotFoundError:
        return jsonify({"message": "Студенты отсутствуют в бд"}), 404
    except ReceivingBookNotFoundError:
        return jsonify({"message": "Выдачи книг отсутствуют в бд"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@receiving_books_bp.route('/students/get_most_popular_book_among_students_by_avg_score', methods=['GET'])
def get_most_popular_book_among_students_by_avg_score():
    """Получить самую популярную книгу среди студентов со средним баллом выше указанного"""

    min_average_score = request.args.get('min_average_score', type=float)
    if min_average_score is None:
        return jsonify({"message": "необходимо передать min_average_score"}), 400

    try:
        with GetService() as service:
            popular_book, num = service.get_most_popular_book_among_students_by_avg_score(min_average_score)
            return jsonify({
            "Топ 1 книга": popular_book.to_dict(),
            "Всего выдач": num
            }), 200
    except StudentNotFoundError:
        return jsonify({"message": "Студенты отсутствуют в бд"}), 404
    except StudentWithThisScoreNotFoundError:
        return jsonify({"message": f"Студенты со средним баллом выше {min_average_score} отсутствуют"}), 404
    except ReceivingBookNotFoundError:
        return jsonify({"message": "Выдачи книг отсутствуют в бд"}), 404
    except Exception as e:
        return jsonify({"message": str(e)}), 500