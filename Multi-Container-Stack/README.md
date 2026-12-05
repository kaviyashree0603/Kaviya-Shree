# Project 04: Multi-Container Stack with Nginx + PostgreSQL

A small Flask application, PostgreSQL database, and Nginx reverse proxy orchestrated with Docker Compose.

## Architecture

```mermaid
flowchart TD
    Browser[Browser / curl :80] --> Nginx[Nginx reverse proxy]
    Nginx -->|app:5000| Flask[Flask application]
    Flask -->|internal network| DB[(PostgreSQL)]
    DB --> Volume[(postgres_data named volume)]
```

Only Nginx publishes a host port. The app and database communicate over the private Compose network. PostgreSQL data is stored in a named volume.

## Project structure

- `docker-compose.yml` — Nginx, app, database, healthcheck, network and persistent volume
- `app/` — Flask API, Python dependencies and non-root Docker image
- `nginx/default.conf` — reverse proxy configuration
- `.env.example` — example database settings

## Run locally

Requirements: Docker Engine and the Docker Compose plugin.

1. Copy `.env.example` to `.env`.
2. Change the sample database password in `.env` to a local password.
3. Start the stack:

```bash
docker compose up -d --build
docker compose ps
```

Check the endpoints:

```bash
curl http://localhost/health
curl http://localhost/visits
curl http://localhost/visits
```

The health endpoint should return JSON with `"status": "ok"` and `"database": "connected"`. Each request to `/visits` increments the PostgreSQL counter.

## Verify persistence

```bash
curl http://localhost/visits
docker compose down
docker compose up -d
curl http://localhost/visits
```

The visit count should continue from its previous value because `docker compose down` preserves the named volume. **Do not use `docker compose down -v`** for this test; that removes the database volume.

## Useful commands

| Command | What it does |
|---|---|
| `docker compose up -d --build` | Builds and starts the services in the background |
| `docker compose ps` | Shows service/container status |
| `docker compose logs -f` | Follows logs from all services |
| `docker compose logs -f app` | Follows application logs |
| `docker compose exec db psql -U appuser -d visits` | Opens a PostgreSQL prompt (adjust values if changed in .env) |
| `docker compose down` | Stops and removes containers and network, preserving named volumes |
| `docker volume ls` | Lists Docker volumes |
| `docker compose config` | Validates and displays the resolved Compose configuration |

## Screenshots to add

After running the stack yourself, save genuine terminal screenshots in `screenshots/` and link them here:

1. `docker compose ps` showing all three services
2. `curl http://localhost/health` showing a successful response
3. Two or more `/visits` requests showing the count increase
4. The count before and after `docker compose down` and `docker compose up -d`, showing persistence

Create the `screenshots/` folder and add the images before submission. Do not use sample or fabricated terminal output.

## Notes

- The example password is for local learning only. Use a strong private value in your local `.env`; never commit real credentials.
- The Flask container runs as the unprivileged `appuser`.
- The database is not published to the host. Only Nginx exposes port 80.
- This is a learning project, not a production-hardened deployment.
