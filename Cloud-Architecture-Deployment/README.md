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

## Submission checklist

- [ ] GitHub repository contains this folder and its files.
- [ ] Render deployment completes successfully.
- [ ] Homepage opens using the public Render URL.
- [ ] Public URL followed by `/health` returns JSON with status `healthy`.
- [ ] Add the real deployed URL to this README after deployment.

**Live deployment URL:** _Add your actual Render URL here after deployment._

## Technologies

Python, Flask, Gunicorn, GitHub, Render.
