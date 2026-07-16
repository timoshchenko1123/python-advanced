from asyncio import ensure_future
from typing import List
from datetime import datetime

from sqlalchemy import select

from db.models.receiving_book import ReceivingBook
from db.models.book import Book
from exceptions import BookNotFoundError, StudentNotFoundError, ReceivingBookNotFoundError, BookAlreadyIssuedError, BookIsOverError, StudentWithThisScoreNotFoundError


class ReceivingBookService:
    def __init__(self, r_b_repo, student_repo, book_repo):
        self.receiving_book_repo = r_b_repo
        self.student_repo = student_repo
        self.book_repo = book_repo


    @staticmethod
    def get_current_month_range():
        """Получить диапозон текущего месяца"""

        today = datetime.today()
        start_month = today.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if start_month.month == 12:
            end_month = start_month.replace(year=start_month.year + 1, month=1)
        else:
            end_month = start_month.replace(month=start_month.month + 1)
        return start_month, end_month


    def get_all_receivings(self) -> List[ReceivingBook] | None:
        """Получить все выдачи"""
        
        return self.receiving_book_repo.get_all_receivings()


    def give_book_to_student(self, book_id: int, student_id: int) -> ReceivingBook:
        """Выдать книгу студенту"""

        book = self.book_repo.get_book_by_id(book_id)
        active_receivings = self.receiving_book_repo.get_quantity_of_active_receivings_need_book(book_id)
        
        if self.student_repo.get_student_by_id(student_id) is None:
            raise StudentNotFoundError
        elif book is None:
            raise BookNotFoundError
        elif self.receiving_book_repo.get_active_receiving_book(book_id, student_id) is not None:
            raise BookAlreadyIssuedError()
        elif book.count - active_receivings <= 0:
            raise BookIsOverError()

        receiving_book_obj = ReceivingBook(
            book_id=book_id,
            student_id=student_id,
            date_of_issue=datetime.today()
        )
        return self.receiving_book_repo.give_book_to_student(receiving_book_obj)


    def take_book_to_library(self, book_id: int, student_id: int) -> bool:
        """Сдать книгу в библиотеку"""

        receiving_book = self.receiving_book_repo.get_active_receiving_book(book_id, student_id)
        if receiving_book is None:
            raise ReceivingBookNotFoundError()
        elif receiving_book.date_of_return is not None:
            return False
        else:
            receiving_book.date_of_return = datetime.today()
            return True


    def get_avg_count_books_receiving_in_month(self) -> int:
        """Получить среднее количество книг, которые студенты брали в этом месяце"""

        if not self.student_repo.get_students():
            raise StudentNotFoundError()
        elif not self.receiving_book_repo.get_all_receivings():
            raise ReceivingBookNotFoundError()

        start_month, end_month = self.get_current_month_range()

        return self.receiving_book_repo.get_avg_count_books_receiving_in_month(start_month, end_month)


    def get_most_popular_book_among_students_by_avg_score(self, min_score: int) -> Book:
        """Получить самую популярную книгу среди студентов, у которых средний балл больше указанного"""
        
        if not self.student_repo.get_students():
            raise StudentNotFoundError()
        elif not self.student_repo.get_students_by_min_score(min_score):
            raise StudentWithThisScoreNotFoundError()
        elif not self.receiving_book_repo.get_all_receivings():
            raise ReceivingBookNotFoundError()
        
        return self.receiving_book_repo.get_most_popular_book_among_students_by_avg_score(min_score)
        
        
        