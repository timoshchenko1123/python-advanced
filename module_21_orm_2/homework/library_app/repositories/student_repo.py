from typing import List, Sequence

from sqlalchemy.orm import Session
from sqlalchemy import select

from db.models.student import Student
from db.models.receiving_books import ReceivingBooks


class StudentRepository:
    def __init__(self, session: Session):
        self.session = session

    def create_student(self, name: str, surname: str, phone: str, email: str, average_score: float, scholarship: bool):
        student = Student(name=name,
                          surname=surname,
                          phone=phone,
                          email=email,
                          average_score=average_score,
                          scholarship=scholarship)
        self.session.add(student)
        return student

    def get_students(self):
        return self.session.scalars(select(Student)).all()

    def get_student_by_id(self, student_id: int) -> Student | None:
        return self.session.get(Student, student_id)

    def delete_student(self, student_id: int) -> bool:
        student = self.session.get(Student, student_id)
        if student is None:
            return False

        self.session.delete(student)
        return True

    def get_scholarship_students(self) -> Sequence[Student]:
        return self.session.scalars(select(Student).where(Student.scholarship.is_(True))).all()
        #более современный вариант, синтаксический сахар, execute под капотом, и .scalars() - достает 1-й эл. из кортежей

    def get_students_with_a_score_above_the_given(self, min_average_score: int) -> Sequence[Student]:
        return self.session.execute(select(Student).where(Student.average_score > min_average_score)).scalars().all()

    def get_debtors(self) -> Sequence[Student]:
        return self.session.scalars(
            select(Student).distinct()
            .join(ReceivingBooks, Student.id == ReceivingBooks.student_id)
            .where(ReceivingBooks.count_date_with_book >= 14)
            .where(ReceivingBooks.date_of_return.is_(None))
        ).all()
