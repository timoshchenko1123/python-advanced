from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import RecipeRepository

from .database import get_db

from .models import Recipe
from .schemas import RecipeCreate, RecipeRead, RecipeReadForList 
from .service import RecipeService
from .exceptions import RecipeNotFoundError, RecipeError


router = APIRouter(tags=["recipes"])


def get_recipe_service(session: AsyncSession = Depends(get_db)) -> RecipeService:
    """Фабрика сервиса на каждый запрос"""

    recipe_repo = RecipeRepository(session=session)
    return RecipeService(recipe_repo=recipe_repo)


@router.post("/recipes", response_model=RecipeRead, status_code=201)
async def create_recipe(payload: RecipeCreate, service: RecipeService = Depends(get_recipe_service)):
    """Создать рецепт"""

    try:
        return await service.create_recipe(payload)
    except RecipeError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/recipes", response_model=List[RecipeReadForList])
async def get_recipes(service: RecipeService = Depends(get_recipe_service)):
    """Получить список всех рецептов"""

    return await service.get_recipes_list()


@router.get("/recipes/{recipe_id}", response_model=RecipeRead)
async def get_recipe(recipe_id: int, service: RecipeService = Depends(get_recipe_service)):
    """Получить рецепт"""

    try:
        return await service.get_recipe(recipe_id)
    except RecipeNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
