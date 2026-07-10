from datetime import date

from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base


class Book(Base):
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    count: Mapped[int] = mapped_column(default=1)
    release_date: Mapped[date] = mapped_column(nullable=False)
    author_id: Mapped[int] = mapped_column(nullable=False)




