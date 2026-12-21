# Hikari Bento — Development Notes

## Current architecture

A Django monolith with server-rendered templates. Django handles page routes, form validation, ORM queries and the admin interface. Supabase PostgreSQL is the intended hosted database. Vercel runs the WSGI app as a Python Function.

## Request flow

1. Browser requests a URL such as `/menu/`.
2. Vercel forwards the request to `api/index.py`.
3. The entrypoint loads `FeaneFoods.wsgi.application`.
4. Django URL routing selects a view from `FeanePlace/views.py`.
5. The view queries the database through Django ORM.
6. Django renders a template and returns HTML.

## Database models

- `Category`: menu category with a unique slug.
- `MenuItem`: menu name, price, description, category, image and availability.
- `Reservation`: guest contact information, booking date/time and party size.
- `Contact`: contact message record.

## Environment variables

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django signing/session secret. Keep it private. |
| `DJANGO_DEBUG` | Local-only debug toggle. Set false in hosted environments. |
| `DATABASE_URL` | Supabase PostgreSQL connection URI. |
| `DJANGO_ALLOWED_HOSTS` | Optional comma-separated host allowlist. |
| `CSRF_TRUSTED_ORIGINS` | Optional comma-separated HTTPS origins. |

The Vercel environment variable is sensitive and must not be printed in logs, committed, or pasted into chat.

## Deploy notes

- Vercel root directory: `FeaneFoods`.
- Python version: 3.12.
- Build collects static assets without connecting to the database.
- At runtime, Django expects a valid PostgreSQL `DATABASE_URL`.
- Supabase's public schema still needs the Django migrations applied before the website can read or write application data.
- Static files are collected and served by WhiteNoise.
- Uploaded menu images must be moved to persistent object storage before relying on production uploads. Vercel's function filesystem is ephemeral.

## Verification commands

Run these from the directory containing `manage.py`:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
python manage.py collectstatic --noinput
python manage.py migrate --plan
```

After confirming `DATABASE_URL` points to the intended Supabase project:

```powershell
python manage.py migrate
python manage.py showmigrations
```

## Known remaining setup items

- Correct the Vercel `DATABASE_URL` value if the build/runtime reports an invalid PostgreSQL URI.
- Apply Django migrations to Supabase.
- Create a Django superuser using a trusted terminal after migrations.
- Configure persistent storage for menu-image uploads.
- Test reservation submission against the hosted database.
- Decide whether the Vercel preview should be publicly accessible or remain protected by Vercel SSO.
