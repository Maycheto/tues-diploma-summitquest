from sqlalchemy import Engine, create_engine

from app.config import get_database_url

engine = create_engine(
    get_database_url(),
    # Check a saved connection before use, in case the database was restarted.
    pool_pre_ping=True,
    # Give up after 3 seconds if the database does not answer.
    connect_args={"connect_timeout": 3},
)


def get_engine() -> Engine:
    """Return the engine. Tests can replace this function."""
    return engine
