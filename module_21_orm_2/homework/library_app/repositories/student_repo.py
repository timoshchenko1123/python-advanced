from typing import List, Dict, Any
from datetime import datetime


from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload

from db.models.receiving_book import ReceivingBook
from db.models.author import Author
from db.models.book import Book
from db.models.student import Student


class StudentRepository:
    def __init__(self, session: Session):
        self.session = session


    def create_student(self, student_obj: Student) -> Student:
        """Создать студента"""

        self.session.add(student_obj)
        self.session.flush()
        return student_obj


    def get_student_by_id(self, student_id: int) -> Student | None:
        """Получить студента по id"""

        return self.session.get(Student, student_id)


    def get_students(self) -> List[Student | None]:
        """получить всех студентов"""

        return self.session.scalars(
            select(Student)
            ).all()


    def get_students_with_rb(self) -> List[Student | None]:
        """получить студентов c подгруженными выдачами"""

        return self.session.scalars(
            select(Student)
            .options(
                selectinload(Student.receiving_books)
            )).all()


    def get_student_with_receving_books_and_books(self, student_id: int) -> Student | None:
        """получить студентов c подгруженными выдачами и книгами"""

        return self.session.scalar(
            select(Student)
            .where(Student.id == student_id)
            .options(
                selectinload(Student.receiving_books)
                .selectinload(ReceivingBook.book)
            )
        )


    def delete_student(self, student_id: int) -> None:
        """удалить студента"""

        return self.session.get(Student, student_id)
        

    def get_scholarship_students(self) -> List[Student]:
        """получить студентов со стипендией"""

        return self.session.scalars(select(Student).where(Student.scholarship.is_(True))).all()
        #более современный вариант, синтаксический сахар, execute под капотом, и .scalars() - достает 1-й эл. из кортежей


    def get_students_by_min_score(self, min_average_score: int) -> List[Student]:
        """получить студентов по заданному мин. баллу"""

        return self.session.execute(select(Student).where(Student.average_score >= min_average_score)).scalars().all()


    def get_debtors(self) -> List[Student]:
        """получить всех должников"""

        return self.session.scalars(
            select(Student).distinct()
            .join(ReceivingBook, Student.id == ReceivingBook.student_id)
            .where(ReceivingBook.count_date_with_book >= 14)
            .where(ReceivingBook.date_of_return.is_(None))
        ).all()


    def get_other_books_by_a_readable_author(self, student_id: int) -> List[Book | None]:
        """Получить список книг, которые студент не читал, при этом другие книги этого автора студент уже брал"""

        readable_author_ids = (
            select(Book.author_id)
            .join(ReceivingBook, Book.id==ReceivingBook.book_id)
            .where(ReceivingBook.student_id==student_id)
            .distinct()
        )

        read_book_ids = (
            select(ReceivingBook.book_id)
            .where(ReceivingBook.student_id==student_id)
        )

        return self.session.scalars(
            select(Book)
            .where(Book.author_id.in_(readable_author_ids))
            .where(Book.id.not_in(read_book_ids))
        ).all()


    def get_top_10_students_who_read_the_most_in_this_year(self, start_year: datetime, end_year: datetime) -> List[Student]:
        """Получить топ 10 читающих студентов в этом году"""

        return self.session.scalars(
            select(Student)
            .join(ReceivingBook, Student.id == ReceivingBook.student_id)
            .where(
                ReceivingBook.date_of_issue >= start_year,
                ReceivingBook.date_of_issue < end_year)
            .group_by(Student.id)
            .order_by(func.count(ReceivingBook.id).desc())
            .limit(10)
        ).all()


    def bulk_create_students(self, students_data: List[Dict[str: Any]]) -> None:
        """Массово импортировать студентов из CSV-файла."""

        self.session.bulk_insert_mappings(Student, students_data)
        
        