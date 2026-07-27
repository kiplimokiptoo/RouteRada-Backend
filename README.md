# RouteRada

A Django REST API and React frontend for saving and viewing travel routes.

## Structure
- backend/ contains the Django REST API
- frontend/ contains the React app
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

Set these environment variables before running:

```bash
export DJANGO_SECRET_KEY=change-me
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
export CORS_ALLOWED_ORIGINS=http://localhost:5173
```

## Frontend setup
```bash
cd frontend
npm install
npm run dev
```

Set:

```bash
VITE_API_URL=http://localhost:8000/api
```

## Docker
```bash
docker compose up --build
```

## Deployment notes
- Deploy the backend to Render or Railway.
- Deploy the frontend to Vercel or Netlify.
- Use a managed PostgreSQL database.
- Set the frontend API URL to the deployed backend URL.
- Add the deployed frontend origin to CORS_ALLOWED_ORIGINS.
