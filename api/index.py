"""Vercel Python serverless entry point for the StokAman Flask API."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND = os.path.join(ROOT, "backend")
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

# Vercel's filesystem is read-only except /tmp. SQLite here is suitable for a
# demo deployment only; use a hosted database for durable production data.
os.environ.setdefault("STOKAMAN_DB_PATH", "/tmp/stokaman.db")

from app import app  # noqa: E402,F401
