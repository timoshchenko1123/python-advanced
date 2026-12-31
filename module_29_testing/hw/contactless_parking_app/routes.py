from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from exceptions import (
    ClientAlreadyExistsError,
    ClientCardNumberNotFoundError,
    ClientNotFoundError,
    ClientParkingAlreadyExistsError,
    ClientParkingNotFoundError,
    NoFreePlacesError,
    ParkingAlreadyExistsError,
    ParkingClosedError,
    ParkingNotFoundError,
)
from repositories.client_parking_repo import ClientParkingRepository
from repositories.client_repo import ClientRepository
from repositories.parking_repo import ParkingRepository
from schemas import (
    ClientCreate,
    ClientParkingCreate,
    ClientParkingRead,
    ClientRead,
    ParkingCreate,
    ParkingRead,
)
from services.client_parking_service import ClientParkingService
from services.client_service import ClientService
from services.parking_service import ParkingService

router = APIRouter(tags=["clients", "parkings", "client_parking"])


def get_client_service(session: Session = Depends(get_db)):
    return ClientService(ClientRepository(session))


def get_parking_service(session: Session = Depends(get_db)):
    return ParkingService(ParkingRepository(session))


def get_client_parking_service(session: Session = Depends(get_db)):
    return ClientParkingService(
        ClientParkingRepository(session),
        ClientRepository(session),
        ParkingRepository(session),
    )


@router.get("/clients", response_model=List[ClientRead])
def get_clients(service: ClientService = Depends(get_client_service)):
    return service.get_clients()


@router.get("/clients/{id}", response_model=ClientRead)
def get_client(id: int, service: ClientService = Depends(get_client_service)):
    try:
        return service.get_client(id)
    except ClientNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/clients", response_model=ClientRead, status_code=201)
def add_client(
    payload: ClientCreate, service: ClientService = Depends(get_client_service)
):
    try:
        return service.add_client(payload)
    except ClientAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/parkings/{id}", response_model=ParkingRead)
def get_parking(id: int, service: ParkingService = Depends(get_parking_service)):
    try:
        return service.get_parking(id)
    except ParkingNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/parkings", response_model=ParkingRead, status_code=201)
def add_parking(
    payload: ParkingCreate, service: ParkingService = Depends(get_parking_service)
):
    try:
        return service.add_parking(payload)
    except ParkingAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.post("/client_parking", response_model=ClientParkingRead, status_code=201)
def check_in_to_the_parking_lot(
    payload: ClientParkingCreate,
    service: ClientParkingService = Depends(get_client_parking_service),
):
    try:
        return service.check_in_to_the_parking_lot(payload)
    except (ClientNotFoundError, ParkingNotFoundError) as e:
        raise HTTPException(status_code=404, detail=str(e))
    except (
        ParkingClosedError,
        NoFreePlacesError,
        ClientParkingAlreadyExistsError,
    ) as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.put("/client_parking", response_model=ClientParkingRead)
def exit_from_the_parking_lot(
    payload: ClientParkingCreate,
    service: ClientParkingService = Depends(get_client_parking_service),
):
    """Выезд с парковки"""

    try:
        return service.exit_from_the_parking_lot(payload)
    except (
        ClientNotFoundError,
        ParkingNotFoundError,
        ClientParkingNotFoundError,
        ClientCardNumberNotFoundError,
    ) as e:
        raise HTTPException(status_code=404, detail=str(e))
