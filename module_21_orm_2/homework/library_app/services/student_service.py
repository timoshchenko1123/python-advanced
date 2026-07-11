from typing import Dict, List

from repositories.student_repo import StudentRepository
from db.models.student import Student


class StudentService:
    def __init__(self, repo: StudentRepository):
        self.repo = repo

    def create_student(self, data: Dict):
        self.repo.create_student(
            name=data['name'],
            surname=data['surname'],
            phone=data['phone'],
            email=data['email'],
            average_score=data['average_score'],
            scholarship=data['scholarship']
        )

    def get_students(self) -> List[Student]:
        return self.repo.get_students()

    def get_student_by_id(self, student_id: int) -> Student:
        return self.repo.get_student_by_id(student_id)

    def get_scholarship_students(self):
        return self.repo.get_scholarship_students()

    def get_students_with_a_score_above_the_given(self, min_average_score: int) -> List[Student]:
        return self.repo.get_students_with_a_score_above_the_given(min_average_score)

    def get_debtors(self) -> List[Student]:
        return self.repo.get_debtors()