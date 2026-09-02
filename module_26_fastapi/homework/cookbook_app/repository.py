from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Recipe


class RecipeRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session


    async def create_recipe(self, title: str, cooking_time: int, ingredients: str, description: str) -> Recipe:
        """Создать рецепт"""

        recipe = Recipe(
            title=title,
            cooking_time=cooking_time,
            ingredients=ingredients,
            description=description
        )
        self.session.add(recipe)
        await self.session.flush()
        return recipe


    async def get_recipe_by_id(self, id: int) -> Recipe | None:
        """Получить рецепт по id"""

        return await self.session.get(Recipe, id)


    async def get_recipe_by_title(self, title: str) -> Recipe | None:
        """Получить рецепт по названию"""

        return await self.session.scalar(select(Recipe).where(Recipe.title==title))


    async def get_recipes_list(self) -> List[Recipe] | None:
        """Получить все рецепты.
        Рецепты отсортированы по популярности, в случае совпадения значений - по времени готовки"""

        result = await self.session.scalars(
            select(Recipe)
            .order_by(
                Recipe.number_of_views.desc(),
                Recipe.cooking_time.asc())
        )
        return result.all()


    async def delete_recipe_by_id(self, recipe: Recipe) -> None:
        """Удалить рецепт по id"""
        
        return await self.session.delete(recipe)


    async def increment_recipe(self, recipe: Recipe) -> Recipe:
        """Увеличить просмотры рецепта на 1"""

        recipe.number_of_views += 1
        await self.session.flush()
        return recipe