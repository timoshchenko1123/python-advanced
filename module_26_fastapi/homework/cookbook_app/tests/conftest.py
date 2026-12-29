import asyncio
from collections.abc import AsyncGenerator

from fastapi.testclient import TestClient
import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from cookbook_app.database import Base, get_db
from cookbook_app.main import app
from cookbook_app.models import Recipe


TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
test_engine = create_async_engine(
    TEST_DATABASE_URL, 
    echo=True, 
    poolclass=StaticPool
    )

TestAsyncSessionLocal = async_sessionmaker(
    bind=test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

async def get_override_db() -> AsyncGenerator[AsyncSession, None]:
    """Получить подменную асинхронную сессию"""

    async with TestAsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


@pytest.fixture(scope="function")
def client():
    """Подготовка клиента для запросов, создание таблиц в бд"""

    async def setup_test_db():
        async with test_engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)
    # Один pool = одно соединение = одна in-memory БД, просто данные в таблицах мы удалим
 
    asyncio.run(setup_test_db())

    app.dependency_overrides[get_db] = get_override_db

    with TestClient(app) as client:
        yield client

    app.dependency_overrides.clear()











# tests/
#   conftest.py          # фикстуры: app, client, db_session
#   test_routes.py       # integration: HTTP + override get_db
#   test_service.py      # unit: логика без FastAPI

# фикстура client = мини-скрипт подготовки: поднять тестовую БД → подменить get_db → отдать TestClient. Всё это в tests/, приложение не меняется.
