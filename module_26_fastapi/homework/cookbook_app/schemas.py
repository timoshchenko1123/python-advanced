from pydantic import BaseModel, Field


class RecipeCreate(BaseModel):
    title: str = Field(description="Название рецепта", min_length=1, max_length=30)
    cooking_time: int = Field(description="Время готовки", ge=1, le=1000)
    ingredients: str = Field(description="Ингредиенты рецепта", min_length=1, max_length=1000)
    description: str = Field(description="Описание рецепта", min_length=1, max_length=1000)

class RecipeRead(BaseModel):
    id: int 
    title: str = Field(description="Название рецепта", min_length=1, max_length=30)
    cooking_time: int = Field(description="Время готовки", ge=1, le=1000)
    number_of_views: int = Field(description="Количество просмотров", ge=0)
    ingredients: str = Field(description="Ингредиенты рецепта", min_length=1, max_length=1000)
    description: str = Field(description="Описание рецепта", min_length=1, max_length=1000)

    class Config:
        orm_mode = True

class RecipeReadForList(BaseModel):
    id: int 
    title: str = Field(description="Название рецепта", min_length=1, max_length=30)
    cooking_time: int = Field(description="Время готовки", ge=1, le=1000)
    number_of_views: int = Field(description="Количество просмотров", ge=0)

    class Config:
        orm_mode = True

    