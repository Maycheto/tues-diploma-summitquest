from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import get_database_url

engine = create_engine(
    get_database_url(),
    # Check a saved connection before use, in case the database was restarted.
    pool_pre_ping=True,
    connect_args={
        # Give up after 3 seconds if the database does not answer.
        "connect_timeout": 3,
        # Use only the "public" schema. Otherwise Alembic also sees the PostGIS
        # system tables in the "topology" schema and tries to remove them.
        "options": "-c search_path=public",
    },
)


class Base(DeclarativeBase):
    """Base class for all database tables. Alembic reads the tables from it."""


def get_engine() -> Engine:
    """Return the engine. Tests can replace this function."""
    return engine
