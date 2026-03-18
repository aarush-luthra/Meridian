from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import app.main
from app.api.deps import get_current_user
from app.db.session import Base
from app.db.session import get_db
from app.models.user import User


SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db() -> Generator:
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user() -> User:
    return User(
        id=1,
        email="tester@meridian.local",
        hashed_password="not-used-in-tests",
        full_name="Meridian Tester",
        is_active=True,
    )


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    app.main.engine = engine

    app.main.app.dependency_overrides[get_db] = override_get_db
    app.main.app.dependency_overrides[get_current_user] = override_get_current_user

    with TestClient(app.main.app) as test_client:
        yield test_client

    app.main.app.dependency_overrides.clear()
