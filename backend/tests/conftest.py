import os
from collections.abc import Iterator

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine, text

from app.config import get_database_url
from app.database import engine
from app.main import app
from tests.database_guard import find_database_problem


def pytest_configure() -> None:
    """Stop before any test if the tests do not use the test database."""
    problem = find_database_problem(
        test_name=os.environ["POSTGRES_DB"],
        app_name=os.environ.get("POSTGRES_APP_DB", ""),
    )
    if problem:
        pytest.exit(f"Tests refused to start. {problem}", returncode=1)


@pytest.fixture
def alembic_config() -> Config:
    return Config("alembic.ini")


@pytest.fixture
def empty_database() -> Iterator[Engine]:
    """Recreate the test database without tables and without PostGIS."""
    url = get_database_url()
    # A database cannot be deleted through a connection to itself.
    admin_engine = create_engine(
        url.set(database="postgres"), isolation_level="AUTOCOMMIT"
    )
    name = admin_engine.dialect.identifier_preparer.quote(url.database)
    with admin_engine.connect() as connection:
        connection.execute(text(f"DROP DATABASE IF EXISTS {name} WITH (FORCE)"))
        connection.execute(text(f"CREATE DATABASE {name} TEMPLATE template0"))
    admin_engine.dispose()

    yield engine
    engine.dispose()


@pytest.fixture
def database(empty_database: Engine, alembic_config: Config) -> Engine:
    """Recreate the test database and run all migrations."""
    command.upgrade(alembic_config, "head")
    return empty_database


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
