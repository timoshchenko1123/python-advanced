from datetime import datetime
from typing import List

from sqlalchemy import (
    INTEGER,
    VARCHAR,
    Boolean,
    CheckConstraint,
    ForeignKey,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Client(Base):
    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(VARCHAR(50), nullable=False)
    surname: Mapped[str] = mapped_column(VARCHAR(50), nullable=False)
    credit_card: Mapped[str] = mapped_column(VARCHAR(50), nullable=False, unique=True)
    car_number: Mapped[str] = mapped_column(VARCHAR(10), nullable=False)

    client_parking: Mapped[List["ClientParking"]] = relationship(
        back_populates="client"
    )


class Parking(Base):
    __tablename__ = "parking"

    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str] = mapped_column(VARCHAR(100), nullable=False, unique=True)
    opened: Mapped[bool] = mapped_column(Boolean)
    count_places: Mapped[int] = mapped_column(nullable=False)
    count_available_places: Mapped[int] = mapped_column(nullable=False)

    client_parking: Mapped[List["ClientParking"]] = relationship(
        back_populates="parking"
    )

    __table_args__ = (
        CheckConstraint(
            "count_available_places >= 0 AND count_available_places <= count_places"
        ),
    )


class ClientParking(Base):
    __tablename__ = "client_parking"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(INTEGER, ForeignKey("clients.id"))
    parking_id: Mapped[int] = mapped_column(INTEGER, ForeignKey("parking.id"))
    time_in: Mapped[datetime] = mapped_column(nullable=False)
    time_out: Mapped[datetime | None] = mapped_column(default=None)

    client: Mapped["Client"] = relationship(back_populates="client_parking")
    parking: Mapped["Parking"] = relationship(back_populates="client_parking")

    # __table_args__ = (
    #     UniqueConstraint("client_id", "parking_id", name="unique_client_parking"),
    # )
    # убираю этот атрибут, так как он нарушает логику приложения,
    # клиент не может заехать на одну и ту же парковку второй раз


# по хорошему, делается еще модель истории заездов/выездов
# для каждой сущности ClientParking, но в тз этого нет
