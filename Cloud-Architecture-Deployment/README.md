# Cloud Architecture Map & First Live Deployment

A beginner-friendly Python Flask application for the cloud deployment task. It provides:
- `/` — a simple homepage.
- `/health` — a JSON health-check endpoint.

## Architecture diagram

```mermaid
flowchart TD
    A[User / Web Browser] --> B[Internet]
    B --> C[Render Cloud Platform]
    C --> D[Gunicorn WSGI Server]
    D --> E[Python Flask Application]
    E --> F[GET / - Homepage]
    E --> G[GET /health - JSON Status]
```

## What each layer does

1. **User / browser:** Sends an HTTP request.
2. **Internet:** Carries the request to the hosting provider.
3. **Render:** Runs the deployed service and provides its public URL.
4. **Gunicorn:** Production WSGI server that receives web requests.
5. **Flask:** Routes requests to the correct endpoint.
6. **Endpoints:** The homepage returns HTML; `/health` returns JSON.

## Run locally

Use Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and start the app:

```bash
pip install -r requirements.txt
python app.py
```

Open:
- Homepage: http://127.0.0.1:5000/
- Health check: http://127.0.0.1:5000/health

Expected health response:

```json
{
  "service": "cloud-architecture-demo",
  "status": "healthy"
}
```

## Deploy to Render

1. Push this folder to a GitHub repository.
2. Sign in to [Render](https://render.com/).
3. Choose **New + → Web Service** and connect the GitHub repository.
4. Set the **Root Directory** to `Cloud-Architecture-Deployment`.
5. Select **Python** runtime if prompted.
6. Build command: `pip install -r requirements.txt`
7. Start command: `gunicorn app:app`
8. Choose an available free instance option, if offered, and deploy.
9. Open the public service URL and append `/health` to test the JSON endpoint.

The included `render.yaml` describes the same service configuration. Free hosting availability and terms can change.

## Project 03: Containerize the Flask app with Docker

The Docker configuration is in this folder:

- `Dockerfile` — uses the lightweight `python:3.11-slim` base image, installs dependencies before copying application code for better layer caching, and runs Gunicorn as the non-root `appuser`.
- `.dockerignore` — excludes Git metadata, virtual environments, environment files, logs, and Python cache files from the build context.

Run all commands below from the `Cloud-Architecture-Deployment` directory.

### Build the image

```bash
docker build -t intern-app:v1 .
docker images intern-app:v1
```

### Start the container

```bash
docker run -d -p 8080:5000 -e APP_ENV=docker --name web1 intern-app:v1
```

### Test the health endpoint

```bash
curl http://localhost:8080/health
docker ps
docker logs web1
```

Expected response:

```json
{"service":"cloud-architecture-demo","status":"healthy"}
```

The application currently returns its health status independently of `APP_ENV`; the environment variable is supplied to demonstrate Docker runtime configuration.

### Stop and remove the container

```bash
docker stop web1
docker rm web1
```

### Docker command notes

| Command | Purpose |
|---|---|
| `docker build -t intern-app:v1 .` | Builds and tags the image. |
| `docker images` | Lists locally available images and their sizes. |
| `docker run -d` | Starts a container in the background. |
| `docker ps` | Lists running containers. |
| `docker logs web1` | Displays the container's output logs. |
| `docker stop web1` | Stops the running container. |
| `docker rm web1` | Removes a stopped container. |

### Screenshots to add before submission

Create a `screenshots/` folder and add genuine screenshots from your own terminal:

1. `screenshots/docker-build.png` — successful `docker build` output.
2. `screenshots/docker-ps.png` — `docker ps` showing `web1` running.
3. `screenshots/health-check.png` — successful `curl http://localhost:8080/health` response.

Do not use fabricated terminal output as evidence. The screenshots must be captured after you run the commands locally.

## Submission checklist

- [ ] GitHub repository contains this folder and its files.
- [ ] Render deployment completes successfully.
- [ ] Homepage opens using the public Render URL.
- [ ] Public URL followed by `/health` returns JSON with status `healthy`.
- [ ] Docker image builds successfully.
- [ ] Container runs as a non-root user and `/health` responds.
- [ ] Add the real terminal screenshots to `screenshots/`.

**Live deployment URL:** _Add your actual Render URL here after deployment._

## Technologies

Python, Flask, Gunicorn, Docker, GitHub, Render.
