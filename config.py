"""Hopnato data app — konfigurace z prostředí."""
import os
from pathlib import Path

APP_NAME = "Hopnato · datová dílna"
DB_PATH = Path(os.environ.get("DB_PATH", "/data/viewer.db"))
# Aplikace čte jen marty. Surová zóna ani stg_ vrstva se sem nikdy nedostanou.
APP_USER = os.environ.get("APP_USER", "")
APP_PASSWORD = os.environ.get("APP_PASSWORD", "")
SYNC_TOKEN = os.environ.get("SYNC_TOKEN", "")
REFRESH_SECONDS = int(os.environ.get("REFRESH_SECONDS", "60"))

# Registry doplňuje registry.py; zde jen sdílené limity.
MAX_PAGE_SIZE = 500
DEFAULT_PAGE_SIZE = 100
