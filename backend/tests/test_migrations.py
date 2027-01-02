from alembic import command
from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import text

POSTGIS_IS_ENABLED = text(
    "SELECT EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'postgis')"
)


def test_migrations_run_on_empty_database(empty_database, alembic_config):
    with empty_database.connect() as connection:
        assert connection.scalar(POSTGIS_IS_ENABLED) is False

    command.upgrade(alembic_config, "head")

    latest_revision = ScriptDirectory.from_config(alembic_config).get_current_head()
    with empty_database.connect() as connection:
        assert connection.scalar(POSTGIS_IS_ENABLED) is True
        context = MigrationContext.configure(connection)
        assert context.get_current_revision() == latest_revision


def test_alembic_ignores_postgis_system_tables(database, alembic_config):
    # The Docker image enables this extension in the application database.
    with database.begin() as connection:
        connection.execute(text("CREATE EXTENSION postgis_topology"))
    # Reconnect, because the extension changes the database settings.
    database.dispose()

    # Raises an error if Alembic wants to change or remove any table.
    command.check(alembic_config)
