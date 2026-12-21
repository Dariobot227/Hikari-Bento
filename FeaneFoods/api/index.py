"""
Vercel's Python Function entrypoint.

Vercel imports this module for incoming requests. Django's WSGI application
then handles the normal URL routing, middleware, templates, and database work.
"""
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "FeaneFoods.settings")

from django.core.wsgi import get_wsgi_application

app = get_wsgi_application()
