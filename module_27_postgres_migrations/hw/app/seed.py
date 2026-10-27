import random
from typing import List

import requests
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models import Coffee, User


def seed_database(session: Session):
    """заполнение бд данными"""

    if session.scalar(select(func.count(Coffee.id))) > 0:
        return 

    coffee_objects: List["Coffee"] = get_coffee_products()
    session.add_all(coffee_objects)
    session.flush()
    coffee_ids: List = session.scalars(select(Coffee.id)).all()

    users_objects: List["User"] = get_random_users(coffee_ids)
    session.add_all(users_objects)


def get_coffee_products() -> List:
    """получение кофе и продуктов"""

    response = requests.get("https://dummyjson.com/products/category/groceries", params={"limit": 10}, timeout=5)
    response.raise_for_status()
    products = response.json()

    coffee_products_for_db = []
    for _coffee in products["products"]:
        coffee = Coffee(
            title=_coffee["title"],
            category=_coffee["category"],
            description=_coffee["description"],
            reviews=[r["comment"] for r in _coffee["reviews"]],
        )
        coffee_products_for_db.append(coffee)
    return coffee_products_for_db

def get_random_users(coffee_ids: List) -> List:
    """получение рандомных пользователей"""

    response = requests.get("https://dummyjson.com/users", params={"limit": 10}, timeout=5)
    response.raise_for_status()
    users = response.json()

    users_for_db = []
    for _user in users["users"][:10]:
        user = User(
            name=_user["firstName"],
            has_sale=random.choice([True, False]),
            address=_user["address"],
            coffee_id=random.choice(coffee_ids)
        )       
        users_for_db.append(user)
    return users_for_db

