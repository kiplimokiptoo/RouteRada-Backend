# RouteRada

A junior-friendly full-stack app for reporting road crowd conditions.

## Structure
- backend/ contains the Django REST API
- frontend/ contains a small Vite + React UI
- docker-compose.yml runs the app locally

## Backend setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Frontend setup
```bash
cd frontend
npm install
npm run dev
```

## Docker
```bash
docker compose up --build
```

## Notes
- JWT authentication is available at /api/auth/login/
- Routes, stops, reports, comments, and favorites are exposed under /api/
