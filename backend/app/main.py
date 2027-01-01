import logging
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import Engine, text
from sqlalchemy.exc import ProgrammingError, SQLAlchemyError

from app.database import get_engine

logger = logging.getLogger(__name__)

app = FastAPI(title="SummitQuest API")


@app.get("/health")
def check_health(engine: Annotated[Engine, Depends(get_engine)]) -> dict[str, str]:
    """Check that the database and PostGIS work."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT postgis_version()"))
    except ProgrammingError as error:
        # The database answered, but the PostGIS function does not exist.
        logger.error("PostGIS check failed: %s", error)
        raise HTTPException(503, "PostGIS is unavailable.")
    except SQLAlchemyError as error:
        logger.error("Database check failed: %s", error)
        raise HTTPException(503, "Database is unavailable.")

    return {"database": "ok", "postgis": "ok"}
