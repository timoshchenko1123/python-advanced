from .models import Recipe
from typing import List
from .schemas import RecipeCreate
from .exceptions import RecipeError, RecipeNotFoundError


class RecipeService():
    def __init__(self, recipe_repo) -> None:
        self.recipe_repo = recipe_repo


    async def create_recipe(self, data: RecipeCreate) -> Recipe:
        """Создать рецепт"""

        if await self.recipe_repo.get_recipe_by_title(data.title) is not None:
            raise RecipeError("Рецепт с таким названием уже существует")

        return await self.recipe_repo.create_recipe(
            title=data.title,
            cooking_time=data.cooking_time,
            ingredients=data.ingredients,
            description=data.description
        )

    
    async def get_recipe(self, id: int) -> Recipe | None:
        """Получить рецепт"""
        
        recipe = await self.recipe_repo.get_recipe_by_id(id)
        if not recipe:
            raise RecipeNotFoundError("Рецепт не найден")
        
        return await self.recipe_repo.increment_recipe(recipe)


    async def get_recipes_list(self) -> List[Recipe] | None:
        """Получить список рецептов"""

        recipes = await self.recipe_repo.get_recipes_list()
        return recipes


    async def delete_recipe_by_id(self, id: int) -> None:
        """Удалить рецепт"""

        recipe = await self.recipe_repo.get_recipe_by_id(id)
        if not recipe:
            raise RecipeNotFoundError("Рецепт не найден")

        return await self.recipe_repo.delete_recipe(recipe)
        