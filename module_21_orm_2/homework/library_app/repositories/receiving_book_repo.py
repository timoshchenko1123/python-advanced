from datetime import datetime
from itertools import count
from typing import List

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from db.models.receiving_book import ReceivingBook
from db.models.book import Book
from db.models.student import Student


class ReceivingBookRepository:
    def __init__(self, session: Session):
        self.session = session


    def get_receiving_book(self, book_id: int, student_id: int) -> ReceivingBook | None:
        """Получить выдачу книги"""

        return self.session.scalar(
            select(ReceivingBook)
            .where(ReceivingBook.book_id == book_id)
            .where(ReceivingBook.student_id == student_id)
        )


    def get_all_receivings(self) -> List[ReceivingBook | None]: 
        """Получить все выдачи книг"""
        
        return self.session.scalars(
            select(ReceivingBook)
        ).all()
        

    def get_quantity_of_active_receivings_need_book(self, book_id) -> ReceivingBook | None:
        """Получить кол-во активных выдач книги"""
        
        return self.session.scalar(
            select(func.count())
            .where(
                ReceivingBook.book_id == book_id,
                ReceivingBook.date_of_return.is_(None)
            )
        )


    def get_active_receiving_book(self, book_id: int, student_id: int) -> ReceivingBook | None:
        """Получить активную выдачу книги определенному студенту"""

        return self.session.scalar(
            select(ReceivingBook)
            .where(
                ReceivingBook.book_id == book_id,
                ReceivingBook.student_id == student_id,
                ReceivingBook.date_of_return.is_(None),
            )
        )
        

    def give_book_to_student(self, receiving_book_obj: ReceivingBook) -> ReceivingBook:
        """Выдать книгу студенту"""

        self.session.add(receiving_book_obj)
        self.session.flush()
        return receiving_book_obj

    
    def get_avg_count_books_receiving_in_month(self, start_month: datetime, end_month: datetime) -> float | None:
        """Получить среднее количество книг, которые студенты брали в этом месяце"""

        count_books_per_student = (
            select(func.count(ReceivingBook.id).label("books_count"))
            .where(
                ReceivingBook.date_of_issue >= start_month,
                ReceivingBook.date_of_issue < end_month,
            )
            .group_by(ReceivingBook.student_id)
            .subquery()
        )

        return self.session.scalar(
            select(func.avg(count_books_per_student.c.books_count))
        )

    
    def get_most_popular_book_among_students_by_avg_score(self, min_score: int) -> tuple[Book, int] | None:
        """Получить самую популярную книгу среди студентов, у которых средний балл больше указанного"""
        
        return self.session.execute(
            select(Book, func.count(ReceivingBook.id).label("receivings_count"))
            .join(ReceivingBook, Book.id == ReceivingBook.book_id)
            .join(Student, ReceivingBook.student_id == Student.id)
            .where(Student.average_score >= min_score)
            .group_by(Book.id)
            .order_by(func.count(ReceivingBook.id).desc())
            .limit(1)
        ).first()
