from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import models
from .database import Base, engine
from .routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()    


app = FastAPI(
    title="Cookbook API",
    description="API кулинарной книги: список рецептов, детали, создание",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(router)

