import re
from typing import List, Sequence

from cafe_repo import CafeRepository
from models import User
from exceptions import CoffeeNotFoundError, CountryNotFoundError
from schemas import UserCreate



class CafeService:
    def __init__(self, cafe_repo: CafeRepository) -> None:
        self.cafe_repo = cafe_repo

    def add_user(self, data: UserCreate) -> User:
        """Создание и добавление пользователя"""
        
        if not self.cafe_repo.get_coffee(data.coffee_id):
            raise CoffeeNotFoundError()

        return self.cafe_repo.add_user(
            name=data.name,
            has_sale=data.has_sale,
            address=data.address,
            coffee_id=data.coffee_id
        )


    def get_users(self) -> Sequence[User | None]:
        """Получить пользователей"""

        return self.cafe_repo.get_users()   





    
    def search_coffees_by_title(self, title: str) -> List[str | None]:
        """Полнотекстовый поиск кофе по названию """
        
        if is_latin(title):
            return self.cafe_repo.search_coffees_by_title(title, "english")
        return self.cafe_repo.search_coffees_by_title(title, "russian")
        
    
    def get_description_from_coffee(self, id, unique):
        """получить описание к кофе"""

        if unique is True:
            return self.cafe_repo.get_unique_description_from_coffee(id)
        return self.cafe_repo.get_description_from_coffee(id)


    def get_users_from_country(self, country: str) -> Sequence[User | None]:
        """Получить пользователей по стране"""
        
        return self.cafe_repo.get_users_from_country(country)
        



    
        
def is_latin(word: str) -> bool:
        """проверка на латинницу"""
        return bool(re.fullmatch(r"[a-zA-Z][a-zA-Z\s]*", word))