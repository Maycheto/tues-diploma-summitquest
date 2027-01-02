from sqlalchemy import create_engine

from app.database import get_engine
from app.main import app


def test_health_when_everything_works(client, database):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"database": "ok", "postgis": "ok"}


def test_health_when_database_is_unavailable(client, caplog):
    # Nothing listens on port 1, so the connection is refused.
    unavailable_engine = create_engine(
        "postgresql+psycopg://user:fake-password@127.0.0.1:1/missing"
    )
    app.dependency_overrides[get_engine] = lambda: unavailable_engine

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"detail": "Database is unavailable."}
    assert "Database check failed" in caplog.text
    assert "fake-password" not in caplog.text


def test_health_when_postgis_is_missing(client, empty_database):
    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"detail": "PostGIS is unavailable."}
