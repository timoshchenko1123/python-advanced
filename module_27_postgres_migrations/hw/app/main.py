from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI

from database import SessionLocal, engine
from seed import seed_database
from routes import router
from models import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    with SessionLocal.begin() as session:
        seed_database(session)
    yield


app = FastAPI(
    title="cafe_api",
    lifespan=lifespan,
    # description="апишка для кафе",
    version="1.0.0"
)

app.include_router(router)



