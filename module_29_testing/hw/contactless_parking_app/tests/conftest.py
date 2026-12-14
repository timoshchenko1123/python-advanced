import pytest
from collections.abc import Generator
from database import Base, get_db

from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker, Session

from main import app


TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(
    TEST_DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    expire_on_commit=False
)

def get_override_db() -> Generator[Session, None, None]:
    """Выдает сессию с подменной бд"""

    with TestSessionLocal() as session:
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise

@pytest.fixture(scope="function")
def client():
    """Подготовить и выдать клиент с приложением"""

    def setup_test_client():
        with test_engine.begin() as conn:
            Base.metadata.drop_all(conn)
            Base.metadata.create_all(conn)

    setup_test_client()

    app.dependency_overrides[get_db] = get_override_db

    with TestClient(app) as client:
        yield client
    
    app.dependency_overrides.clear()


