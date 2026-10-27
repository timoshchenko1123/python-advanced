from typing import Sequence

from sqlalchemy.orm import Session
from sqlalchemy import func, select 

from models import User, Coffee


class CafeRepository:
    def __init__(self, session: Session) -> None:
        self.session = session


    def add_user(self, name: str, has_sale: bool, address: str, coffee_id: int) -> User:
        """Создание и добавление пользователя"""

        user = User(
            name=name,
            has_sale=has_sale, 
            address=address,
            coffee_id=coffee_id
        )
        self.session.add(user)
        self.session.flush()
        return user


    def get_coffee(self, id: int) -> Coffee | None:
        """Получение кофе по id"""

        return self.session.get(Coffee, id)


    def get_users(self) -> Sequence[User | None]:
        """Получить пользователей"""

        return self.session.scalars(select(User)).all()   


    def search_coffees_by_title(self, title: str, lang: str) -> Sequence[Coffee | None]:
        """Поиск кофе по названию"""

        stmt = select(Coffee).where(
            func.to_tsvector(Coffee.title, lang).bool_op("@@")(
                func.plainto_tsquery(lang, title)
            )
        )
        return self.session.scalars(stmt).all()

    
    def get_unique_description_from_coffee(self, id: int) -> Sequence[str] | None:
        """Уникальные слова из описания кофе"""
        
        words = func.regexp_split_to_table(func.lower(Coffee.description), r"\s+")
        return self.session.scalars(select(words).where(Coffee.id == id).distinct()).all()
    
    
    def get_description_from_coffee(self, id: int) -> Sequence[str] | None:
        """Получить описание кофе"""
        
        return self.session.scalar(select(Coffee.description).where(Coffee.id == id))

    
    def get_users_from_country(self, country: str) -> Sequence[User | None]:
        """получить пользователей по стране"""

        return self.session.scalars(select(User).where(User.address["country"]) == country).all()