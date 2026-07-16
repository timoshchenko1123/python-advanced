from datetime import datetime

from sqlalchemy import String, case, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.hybrid import hybrid_property

from db.models.base import Base


class ReceivingBook(Base):
    __tablename__ = "receiving_books"

    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"), nullable=False)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), nullable=False)

    date_of_issue: Mapped[datetime] = mapped_column(nullable=False)
    date_of_return: Mapped[datetime | None] = mapped_column(nullable=True)

    student: Mapped["Student"] = relationship(back_populates="receiving_books")
    book: Mapped["Book"] = relationship(back_populates="receiving_books")

    def to_dict(self):
        return {
            "id": self.id,
            "book_id": self.book_id,
            "student_id": self.student_id,
            "date_of_issue": self.date_of_issue,
            "date_of_return": self.date_of_return
        }

    @hybrid_property
    def count_date_with_book(self):
        end_date = self.date_of_return or datetime.now()
        return (end_date - self.date_of_issue).days

    @count_date_with_book.expression
    def count_date_with_book(cls):
        return func.julianday(
            case(
                (cls.date_of_return.is_(None), func.current_timestamp()),
                else_=cls.date_of_return
            )
        ) - func.julianday(cls.date_of_issue)

