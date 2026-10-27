from typing import List

from sqlalchemy import Boolean, ForeignKey, JSON, VARCHAR
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship



class Base(DeclarativeBase):
    pass


class Coffee(Base):
    __tablename__ = "coffee"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(VARCHAR(200), nullable=False)
    category: Mapped[str|None] = mapped_column(VARCHAR(200))
    description: Mapped[str|None] = mapped_column(VARCHAR(200))
    reviews: Mapped[List[str | None]] = mapped_column(ARRAY(VARCHAR))

    users: Mapped[List["User"]] = relationship(back_populates="coffee")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(VARCHAR(50), nullable=False)
    surname: Mapped[str] = mapped_column(VARCHAR(50), nullable=True)
    # has_sale: Mapped[bool|None] = mapped_column(Boolean)
    address: Mapped[dict|None] = mapped_column(JSON)
    coffee_id: Mapped[int|None] = mapped_column(ForeignKey("coffee.id"))

    coffee: Mapped["Coffee | None"] = relationship(back_populates="users")