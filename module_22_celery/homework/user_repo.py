from typing import List

from sqlalchemy import select
from db.user_model import User


class UserRepository:
    def __init__(self, session) -> None:
        self.session = session

    def add_user(self, user_obj: User) -> User:
        self.session.add(user_obj)
        self.session.flush()
        return user_obj

    def get_user_by_email(self, user_email: str) -> User | None:
        return self.session.scalar(select(User).where(User.email==user_email))

    def get_subscribers(self) -> List[User] | None:
        """получить подписчиков рассылки"""

        return self.session.scalars(
            select(User)
            .where(User.subscribed_to_the_newsletter.is_(True))
            ).all()