# Backend

This folder contains the SummitQuest API, built with Python and FastAPI. It stores its data in PostgreSQL with PostGIS.

See the [main README](../README.md) for how to start the project, run the migrations and run the tests.

## Structure

- `app/`: the application
- `migrations/`: database migrations
- `tests/`: automated tests

## Creating a migration

Run these commands in PowerShell from the main project folder.

1. Create a migration from the changes in the code:

   ```powershell
   docker compose exec backend alembic revision --autogenerate -m "describe the change"
   ```

2. Read the new file in `migrations/versions/` and correct it if needed.
3. Run it:

   ```powershell
   docker compose exec backend alembic upgrade head
   ```

To check that the code and the database match, run `docker compose exec backend alembic check`.

## Library versions

- `requirements.txt`: libraries chosen for the application.
- `requirements-dev.txt`: libraries used only for automated tests.
- `constraints.txt`: exact versions of all libraries, including indirect ones. This file is generated. Do not edit it by hand.

To update a library:

1. Change its version in `requirements.txt` or `requirements-dev.txt`.
2. Regenerate `constraints.txt` from the main project folder in PowerShell:

   ```powershell
   docker run --rm -v "${PWD}/backend:/code" -w /code python:3.14-slim sh -c "pip install -q -r requirements.txt -r requirements-dev.txt && pip freeze > constraints.txt"
   ```

3. Rebuild and restart the backend:

   ```powershell
   docker compose up -d --build
   ```

4. Run the tests.
