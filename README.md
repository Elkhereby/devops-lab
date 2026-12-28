# DevOps Lab

A small Python application for practicing deployment and operations.

## Run the app

```bash
python3 -u app.py
```

The app listens at http://127.0.0.1:8000.

## Endpoints

- `/` — welcome message
- `/health` — basic health check
- `/version` — application version

## Check health

```bash
bash check-health.sh
```

Check a different URL:

```bash
bash check-health.sh http://127.0.0.1:8000/health
```
