# SummitQuest

SummitQuest is a mobile app for mountain hiking in Bulgaria. It is planned to include:

- a catalogue of places
- route planning
- GPS recording of hikes
- confirmation that the destination was reached
- hike history with statistics

## Status

In early development. The backend and the database run locally, but they do not contain any app features yet. The mobile app has not been started.

## Technologies

- **Mobile app:** React Native with Expo, for iPhone
- **Backend:** Python with FastAPI
- **Database:** PostgreSQL with PostGIS
- **Local environment:** Docker Compose

## Project structure

```text
.
├── backend/       Backend API, migrations and tests
├── mobile/        Mobile app
├── compose.yaml   Docker services: database, backend and tests
└── .env.example   Example database settings
```

## Getting started

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/). Python runs only inside Docker, so you do not have to install it.

Run all commands in PowerShell from the main project folder.

### First start

1. Create your settings file:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Open `.env` and replace the example password. Use only letters and digits.
3. Start the database and the backend:

   ```powershell
   docker compose up -d
   ```

4. Run the database migrations:

   ```powershell
   docker compose exec backend alembic upgrade head
   ```

5. Open <http://localhost:8000/health>. The expected answer is:

   ```json
   {"database":"ok","postgis":"ok"}
   ```

### Addresses

| Service | Address | Reachable from |
|---|---|---|
| Backend | `http://localhost:8000` | This computer and the local network |
| API documentation | `http://localhost:8000/docs` | This computer and the local network |
| Database | `127.0.0.1:5434` | This computer only |

Stop the project when you use a public network, because other devices in it may reach the backend.

## Everyday commands

| Task | Command |
|---|---|
| Start | `docker compose up -d` |
| Show the status | `docker compose ps` |
| Show the backend log | `docker compose logs -f backend` |
| Stop and keep the data | `docker compose down` |

> **Warning:** `docker compose down -v` permanently deletes the database and all data in it. Do not add `-v` if you want to keep the data.

## Migrations

Migrations change the structure of the database. They do not run automatically.

Run all new migrations:

```powershell
docker compose exec backend alembic upgrade head
```

Show the current migration:

```powershell
docker compose exec backend alembic current
```

See [backend/README.md](backend/README.md) for how to create a migration.

## Tests

The database container starts automatically if it is not running:

```powershell
docker compose run --rm --build tests
```

The tests delete and recreate the database named in `POSTGRES_TEST_DB`. They refuse to start if its name does not end with `_test` or if it is the same as the application database. Do not run the tests in two terminals at the same time.
