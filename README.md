# Kapade

Two-sided Nigerian marketplace for home and trade services — connecting Lagos homeowners and renters with skilled local artisans (carpenters, plumbers, electricians, welders, mechanics).

## Monorepo layout

```
kapade/
  frontend/   — Next.js 14 (App Router, TypeScript, Tailwind CSS)
  backend/    — Django + DRF + JWT auth
  README.md
```

---

## Prerequisites

| Tool | Version |
|------|---------|
| Node.js | 18+ |
| Python | 3.11+ |
| npm | 9+ |

---

## Frontend — local setup

```bash
cd frontend
cp .env.local.example .env.local   # edit if needed
npm install
npm run dev
```

Runs on http://localhost:3000.

**Environment variables** (`.env.local`):

| Variable | Default | Description |
|----------|---------|-------------|
| `NEXT_PUBLIC_API_BASE_URL` | `http://127.0.0.1:8000` | Django backend URL |

---

## Backend — local setup

```bash
cd backend

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env — at minimum set DJANGO_SECRET_KEY

# Run migrations
python manage.py migrate

# (Optional) Create a superuser
python manage.py createsuperuser

# Start the dev server
python manage.py runserver
```

Runs on http://127.0.0.1:8000.

**Environment variables** (`.env`):

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DJANGO_SECRET_KEY` | Yes | — | Django secret key |
| `DJANGO_DEBUG` | No | `True` | Debug mode |
| `CORS_ALLOWED_ORIGINS` | No | `http://localhost:3000,...` | Comma-separated allowed origins |
| `DATABASE_URL` | No | `sqlite:///db.sqlite3` | Database URL (use `postgres://...` in prod) |
| `ALLOWED_HOSTS` | No | `*` | Comma-separated allowed hosts |

---

## API overview

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/api/v1/auth/register` | Public | Register (customer or artisan) |
| POST | `/api/v1/auth/login` | Public | Login — returns JWT pair |
| POST | `/api/v1/auth/refresh` | Public | Refresh access token |
| GET/PATCH | `/api/v1/users/me` | JWT | Current user profile |
| GET | `/api/v1/artisans` | Public | List artisans (filter: category, lat, lng, radius) |
| GET/POST | `/api/v1/services` | Public/Artisan | List or create services |
| GET/PATCH/DELETE | `/api/v1/services/{id}` | Artisan | Manage own service |
| GET/POST | `/api/v1/jobs` | JWT | List or post job requests |
| GET | `/api/v1/jobs/{id}` | JWT | Job detail |
| POST | `/api/v1/jobs/{id}/quotes` | Artisan | Submit a quote |
| POST | `/api/v1/quotes/{id}/accept` | Customer | Accept quote (creates booking) |
| GET | `/api/v1/bookings` | JWT | List user bookings |
| POST | `/api/v1/bookings/{id}/status` | JWT | Update booking status |
| POST | `/api/v1/bookings/{id}/review` | Customer | Leave a review |
| GET | `/api/v1/artisans/{id}/reviews` | Public | Reviews for an artisan |

Admin panel: http://127.0.0.1:8000/admin/
