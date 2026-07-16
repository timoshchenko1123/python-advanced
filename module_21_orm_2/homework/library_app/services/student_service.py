from typing import Dict, List, Any, BinaryIO
from datetime import datetime
from io import TextIOWrapper
import csv

from repositories.student_repo import StudentRepository
from repositories.author_repo import AuthorRepository
from repositories.book_repo import BookRepository
from repositories.receiving_book_repo import ReceivingBookRepository
from db.models.student import Student
from db.models.book import Book
from exceptions import AuthorNotFoundError, BookNotFoundError, StudentNotFoundError, ReceivingBookNotFoundError

class StudentService:
    def __init__(self, book_repo: BookRepository, r_b_repo: ReceivingBookRepository, student_repo: StudentRepository, author_repo: AuthorRepository):
        self.book_repo = book_repo
        self.r_b_repo = r_b_repo
        self.student_repo = student_repo
        self.author_repo = author_repo


    @staticmethod
    def get_current_year_range():
        """Получить диапозон текущего года"""

        today = datetime.today()
        start_year = datetime(today.year, 1, 1, 0, 0, 0)
        end_year = datetime(today.year + 1, 1, 1, 0, 0, 0)
        return start_year, end_year


    def create_student(self, name: str, surname: str, phone: str, email: str, average_score: float, scholarship: bool) -> Student:
        """Создать студента"""

        student_obj = Student(name=name,
                          surname=surname,
                          phone=phone,
                          email=email,
                          average_score=average_score,
                          scholarship=scholarship)
        return self.student_repo.create_student(student_obj)


    def get_students(self) -> List[Student]:
        """получить всех студентов"""

        return self.student_repo.get_students()


    def get_student_by_id(self, student_id: int) -> Student:
        """Получить студента по id"""

        return self.student_repo.get_student_by_id(student_id)


    def get_scholarship_students(self):
        """получить студентов со стипендией"""

        return self.student_repo.get_scholarship_students()


    def get_students_by_min_score(self, min_average_score: int) -> List[Student]:
        """получить студентов по заданному мин. баллу"""
        
        return self.student_repo.get_students_by_min_score(min_average_score)


    def get_debtors(self) -> List[Student]:
        """получить всех должников"""

        return self.student_repo.get_debtors()


    def get_other_books_by_a_readable_author(self, student_id: int) -> List[Book]:
        """Получить список книг, которые студент не читал, при этом другие книги этого автора студент уже брал"""

        student = self.student_repo.get_student_with_receving_books_and_books(student_id)

        if student is None:
            raise StudentNotFoundError()
        elif not student.receiving_books:
            raise ReceivingBookNotFoundError()
        
        other_books = self.student_repo.get_other_books_by_a_readable_author(student_id)

        # receiving_books_ids = {receiving_book.book_id for receiving_book in student.receiving_books}
        # processed_author_ids = set()
        # other_books = []

        # for receiving_book in student.receiving_books:
        #     author_id = receiving_book.book.author_id
        #     if not author_id in processed_author_ids:
        #         author = self.author_repo.get_author_with_books_only(author_id)
        #         for book in author.books:
        #             if book.id not in receiving_books_ids:
        #                 other_books.append(book)
                
        #         processed_author_ids.add(author_id)

        # эффективнее доставать данные сразу на уровне бд. А это для тренировки.

        return other_books


    def get_top_10_students_who_read_the_most_in_this_year(self) -> List[Student]:
        """Получить топ 10 читающих студентов в этом году"""

        if not self.student_repo.get_students():
            raise StudentNotFoundError()
        elif not self.r_b_repo.get_all_receivings():
            raise ReceivingBookNotFoundError()

        start_year, end_year = self.get_current_year_range()

        return self.student_repo.get_top_10_students_who_read_the_most_in_this_year(start_year, end_year)


    @staticmethod
    def _parse_average_score(value: str, line_number: int) -> float:
        """Подготовка среднего балла для словаря с данными"""

        try:
            return float(value.strip().replace(",", "."))
        except ValueError:
            raise ValueError(f"Строка {line_number}: average_score должен быть числом")

    @staticmethod
    def _parse_bool(value: str, line_number: int) -> bool:
        """Подготовка булевых данных"""

        normalized_value = value.strip().lower()
        if normalized_value in {"true", "1", "yes", "да"}:
            return True
        if normalized_value in {"false", "0", "no", "нет"}:
            return False
        else:
            raise ValueError(f"Строка {line_number}: scholarship должен быть true/false")

    def _prepare_student_csv_row(self, row: dict, line_number: int) -> Dict[str, Any]:
        """Подготовка данных о студенте"""

        name = row["name"].strip()
        surname = row["surname"].strip()
        phone = row["phone"].strip()
        email = row["email"].strip()
        if not name or not surname or not phone or not email:
            raise ValueError(f"Строка {line_number}: name, surname, phone, email обязательны")

        return {
            "name": name,
            "surname": surname,
            "phone": phone,
            "email": email,
            "average_score": self._parse_average_score(row.get("average_score"), line_number),
            "scholarship": self._parse_bool(row.get("scholarship"), line_number)
        }

    def import_students_from_csv(self, file_stream: BinaryIO) -> int:
        """Массово импортировать студентов из CSV-файла."""

        REQUIRED_CSV_COLUMNS = {
            "name",
            "surname",
            "phone",
            "email",
            "average_score",
            "scholarship"
        }

        text_file = TextIOWrapper(file_stream, encoding="utf-8-sig", newline="")
        reader = csv.DictReader(text_file, delimiter=";")

        if reader.fieldnames is None:
            raise ValueError("CSV-файл пустой")
        
        missing_columns = REQUIRED_CSV_COLUMNS - set(reader.fieldnames)
        if missing_columns:
            raise ValueError(f"В CSV отсутствуют колонки: {' '.join(missing_columns)}")
        
        students_data = []
        for line_num, row in enumerate(reader, start=2):
            if any(row[column] in (None, "") for column in REQUIRED_CSV_COLUMNS):
                raise ValueError(f"В строке CSV: {line_num} отсутствуют обязательные значения")

            students_data.append(self._prepare_student_csv_row(row, line_num))
        
        if not students_data:
            raise ValueError("CSV-файл не содержит данных о студентах")

        self.student_repo.bulk_create_students(students_data)

        return len(students_data)


