from .database import Base
from sqlalchemy.orm import Mapped, mapped_column


class Recipe(Base):
    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    cooking_time: Mapped[int] = mapped_column(nullable=False)
    number_of_views: Mapped[int] = mapped_column(nullable=False, default=0)
    ingredients: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str] = mapped_column(nullable=False)

    # сделать сначала в json, потом отдельную сущность ингредиентов, для связи