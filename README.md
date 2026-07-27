# RouteRada

A junior-friendly backend service for reporting road crowd conditions.

## Structure
- backend/ contains the Django REST API
- docker-compose.yml runs the API locally with PostgreSQL

## Backend setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Docker
```bash
docker compose up --build
```

## Notes
- JWT authentication is available at /api/auth/login/
- Routes, stops, reports, comments, and favorites are exposed under /api/
