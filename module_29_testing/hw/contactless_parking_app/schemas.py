from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ClientCreate(BaseModel):
    name: str = Field(description="Имя клиента", min_length=1, max_length=50)
    surname: str = Field(description="Фамилия клиента", min_length=1, max_length=50)
    credit_card: str = Field(
        description="Номер кредитной карты клиента", min_length=16, max_length=50
    )
    car_number: str = Field(
        description="Регистрационный номер клиента", min_length=7, max_length=10
    )


class ClientRead(BaseModel):
    id: int
    name: str
    surname: str
    credit_card: str
    # в проде не возвращают кредитную карту, или ставят "****"
    car_number: str

    model_config = ConfigDict(from_attributes=True)


class ParkingCreate(BaseModel):
    address: str = Field(description="Адресс парковочной зоны")
    opened: bool = Field(
        default=True, description="Состояние парковки: открыто (True) / закрыто (False)"
    )
    count_places: int = Field(description="Количество мест", ge=1)


class ParkingRead(BaseModel):
    id: int
    address: str
    opened: bool
    count_places: int
    count_available_places: int

    model_config = ConfigDict(from_attributes=True)


class ClientParkingCreate(BaseModel):
    client_id: int = Field(description="id клиента")
    parking_id: int = Field(description="id парковки")


class ClientParkingRead(BaseModel):
    id: int
    client_id: int
    parking_id: int
    time_in: datetime
    time_out: datetime | None

    model_config = ConfigDict(from_attributes=True)
