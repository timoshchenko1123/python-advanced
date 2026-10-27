from pydantic import BaseModel, ConfigDict, Field


class CoffeeRead(BaseModel):
    id: int
    title: str
    category: str | None = None
    description: str | None = None
    reviews: list[str] | None = None
    
    model_config = ConfigDict(from_attributes=True)


class Address(BaseModel):
    country: str = Field(min_length=1, max_length=100)
    city: str | None = None
    address: str | None = None

class UserCreate(BaseModel):
    name: str = Field(description="имя юзера", min_length=1, max_length=30)
    has_sale: bool | None = Field(default=None, description="наличие скидки у пользователя (True/False)")
    address: Address | None = None
    coffee_id: int = Field(description="кофе id для юзера")

class UserRead(BaseModel):
    id: int 
    name: str
    has_sale: bool | None
    address: dict | None
    coffee_id: int | None
    coffee: CoffeeRead | None = None

    model_config = ConfigDict(from_attributes=True)

