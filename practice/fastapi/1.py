from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr


app = FastAPI()


# DTO / schema: валидация входа, сериализация выхода, документация в OpenAPI.

class AuthorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=30)
    surname: str = Field(min_length=1, max_length=50)
    age: int = Field(ge=1, le=150)

class AuthorRead(BaseModel):
    id: int
    name: str = Field(min_length=1, max_length=30)
    surname: str = Field(min_length=1, max_length=50)
    age: int = Field(ge=1, le=150)

    class Config:
        orm_mode = True


@app.get("/async/hello")
async def hello_world():
    return {"message: Hello World"}


@app.post("/authors", response_model=AuthorRead, status_code=201)
async def create_author(author: AuthorCreate) -> AuthorRead:
    author = AuthorRead(
        id=1,
        name=author.name,
        surname=author.surname,
        age=author.age
    )

    return author