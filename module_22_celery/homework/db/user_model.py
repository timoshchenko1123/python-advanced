from typing import Dict
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from db.base_model import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    subscribed_to_the_newsletter: Mapped[bool] = mapped_column(default=True)
    

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "subscribed_to_the_newsletter": self.subscribed_to_the_newsletter
        }