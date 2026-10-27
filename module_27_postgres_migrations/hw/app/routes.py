from fastapi import Depends, APIRouter, HTTPException

from sqlalchemy.orm import Session

from schemas import UserCreate, UserRead, CoffeeRead
from cafe_repo import CafeRepository
from cafe_service import CafeService
from database import get_db
from exceptions import CoffeeNotFoundError, CountryNotFoundError


router = APIRouter(tags=["users", "coffees", "helloo"])


def get_cafe_service(session: Session = Depends(get_db)):
    cafe_repo = CafeRepository(session)
    cafe_service = CafeService(cafe_repo)
    return cafe_service


@router.get("/helloo/{username}")
def say_hello(username: str):
    return f"hello {username}"


@router.post("/users", response_model=UserRead)
def add_user(payload: UserCreate, service: CafeService = Depends(get_cafe_service)):
    try:
        return service.add_user(payload)
    except CoffeeNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/users", response_model=list[UserRead])
def get_users(service: CafeService = Depends(get_cafe_service)):
    """Получить пользователей"""

    return service.get_users()


@router.get("/coffees/search", response_model=list[CoffeeRead])
def search_coffees_by_title(title: str, service: CafeService = Depends(get_cafe_service)):
    return service.search_coffees_by_title(title)


@router.get("/coffees/desctiprion/{id}")
def get_description_from_coffee(id:int, unique: bool = False, service = Depends(get_cafe_service)):
    """получить описание к кофе"""      

    description: str = service.get_description_from_coffee(id, unique)


@router.get("/users/search")
def get_users_in_country(country: str, service = Depends(get_cafe_service)):
    """Получить пользователей по стране"""
    
    return service.get_users_from_country(country)





# соблюдаются ли пункты по REST API?