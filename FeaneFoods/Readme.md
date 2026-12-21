# Hikari Bento Restaurant Website

Hikari Bento is a Django restaurant website for browsing the menu and making table reservations. The Django application uses PostgreSQL on Supabase and is deployed as a Python Function on Vercel.

## Stack

- Python 3.12
- Django 6.0.1
- PostgreSQL on Supabase
- Django templates, Bootstrap, jQuery
- Vercel Python Functions and WhiteNoise static files

## Project layout

- `FeaneFoods/`: Django project settings, URL configuration and WSGI application.
- `FeanePlace/`: restaurant models, forms, views, admin and tests.
- `templates/`: Django HTML templates.
- `static/`: CSS, JavaScript, fonts and static images.
- `api/index.py`: Vercel request entrypoint.
- `vercel.json`: Vercel build, static asset inclusion and request routing.

## Local setup

Run these commands from this directory (the directory containing `manage.py`):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a local `.env` file with `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=true`, and optionally `DATABASE_URL`. Never commit the `.env` file or share database passwords in chat.

For local development without `DATABASE_URL`, Django uses a local SQLite database.

## Database setup

The hosted application uses the `POSTGRES_URL` connection string supplied automatically by the Vercel Marketplace Supabase integration. `DATABASE_URL` is retained only as a fallback for manual setups. In Vercel, configure `DATABASE_URL` for Production and Preview. Use the Supabase Session Pooler connection string for serverless workloads unless the deployment environment supports direct IPv6 database connections.

Apply Django migrations from a trusted terminal after setting `DATABASE_URL` in that terminal:

```powershell
python manage.py migrate
python manage.py check
python manage.py test
```

Do not put the database password in source code, a commit, or a public client-side variable.

## Vercel deployment

The Vercel project root directory should be `FeaneFoods`. The project uses Vercel's generic Python framework preset and the included `vercel.json` configuration; Django is served through the Python Function in `api/index.py`. Vercel installs packages from `requirements.txt`, runs `collectstatic`, and sends page requests to the WSGI function.

Required Vercel environment variables:

- `DJANGO_SECRET_KEY`: generated secret, configured for Production, Preview and Development.
- `POSTGRES_URL`: Supabase PostgreSQL URI automatically supplied by the Vercel Marketplace integration (preferred).
- `DATABASE_URL`: optional fallback for local/manual setups; it is not required when `POSTGRES_URL` is present.
- `DJANGO_ALLOWED_HOSTS`: optional comma-separated host allowlist; defaults include Vercel domains.
- `CSRF_TRUSTED_ORIGINS`: optional comma-separated HTTPS origins; defaults include Vercel domains.

## Static files and uploads

WhiteNoise serves collected static assets. Uploaded menu images are different from static assets: Vercel's function filesystem is ephemeral. Before accepting new menu-image uploads in production, configure persistent object storage (for example, a private Supabase Storage bucket with an authenticated upload flow). Do not rely on local `MEDIA_ROOT` for permanent production uploads.

## Tests

```powershell
python manage.py check
python manage.py test
python manage.py collectstatic --noinput
```

## Main features

- Browse the menu and filter by category.
- Search menu items by name, description or category.
- Submit a table reservation from the home page or booking page.
- Manage categories, menu items, reservations and contact records through Django Admin.
