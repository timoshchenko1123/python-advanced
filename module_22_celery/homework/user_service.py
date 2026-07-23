from typing import List

from db.user_model import User


class UserService:
    def __init__(self, user_repo) -> None:
        self.user_repo = user_repo


    def subscribe_user_to_the_newsletter(self, user_name: str, user_email: str) -> User:
        """подписать пользователя на рассылку"""

        user_obj = self.user_repo.get_user_by_email(user_email)
        if not user_obj:
            user_obj = User(
                name=user_name,
                email=user_email
                )

        elif user_obj and user_obj.subscribed_to_the_newsletter == False:
            user_obj.subscribed_to_the_newsletter = True
        elif user_obj and user_obj.subscribed_to_the_newsletter == True:
            raise ValueError("пользователь уже подписан на рассылку")

        return self.user_repo.add_user(user_obj)


    def unsubscribe_user_to_the_newsletter(self, user_mail: str) -> User:
        """отписать пользователя от рассылки"""

        user_obj = self.user_repo.get_user_by_email(user_mail)
        if not user_obj:
            raise ValueError("Ошибка, почта не найдена")
        elif user_obj.subscribed_to_the_newsletter == False:
            raise ValueError("Ошибка, пользователь отписан от рассылки")

        user_obj.subscribed_to_the_newsletter = False
        return self.user_repo.add_user(user_obj)


    def get_subscribers(self) -> List[User] | None:
        """получить подписчиков рассылки"""

        return self.user_repo.get_subscribers()