# Backend

This folder contains the SummitQuest API, built with Python and FastAPI. It will store its data in PostgreSQL with PostGIS.

The backend and the database run locally with Docker Compose.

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
