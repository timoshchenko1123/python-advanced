from datetime import datetime

from sqlalchemy import String, case, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.ext.hybrid import hybrid_property

from db.models.base import Base


class ReceivingBooks(Base):
    __tablename__ = "receiving_books"

    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(nullable=False)
    student_id: Mapped[int] = mapped_column(nullable=False)
    date_of_issue: Mapped[datetime] = mapped_column(nullable=False)
    date_of_return: Mapped[datetime | None] = mapped_column(nullable=True)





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

