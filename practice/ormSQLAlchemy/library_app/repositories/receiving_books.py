from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from db.models.receiving_books import ReceivingBooks


class ReceivingBooksRepository:
    def __init__(self, session: Session):
        self.session = session

    def give_book_to_student(self, book_id: int, student_id: int) -> None:
        book_delivery = ReceivingBooks(
            book_id=book_id,
            student_id=student_id,
            date_of_issue=datetime.today()
        )
        self.session.add(book_delivery)

    def take_book_to_library(self, book_id: int, student_id: int) -> bool:
        the_issued_book = self.session.scalar(
            select(ReceivingBooks)
            .where(ReceivingBooks.book_id == book_id)
            .where(ReceivingBooks.student_id == student_id)
            .where(ReceivingBooks.date_of_return.is_(None)))
        if the_issued_book is None:
            return False

        the_issued_book.date_of_return = datetime.now()
        return True