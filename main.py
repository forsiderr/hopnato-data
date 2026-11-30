"""Hopnato data app — vstupní bod.

Modularita: nová doména = nový soubor v app/routers/ a jeden include_router.
Nová tabulka v UI = jeden záznam v app/registry.py.
"""
import base64
import secrets
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from . import config
from .routers import meta, sync, tables

STATIC = Path(__file__).parent / "static"
REPORTS = Path(__file__).parent / "reports"

app = FastAPI(title=config.APP_NAME, docs_url="/api/docs", openapi_url="/api/openapi.json")
app.include_router(meta.router)
app.include_router(tables.router)
app.include_router(sync.router)
app.mount("/static", StaticFiles(directory=str(STATIC)), name="static")
if REPORTS.exists():
    app.mount("/report", StaticFiles(directory=str(REPORTS), html=True), name="reports")


@app.middleware("http")
async def basic_auth(request: Request, call_next):
    if not (config.APP_USER and config.APP_PASSWORD):
        return await call_next(request)          # auth vypnutá = lokální režim
    if request.url.path.startswith("/api/sync") or request.url.path == "/healthz":
        return await call_next(request)           # sync má vlastní token, healthcheck je bez auth
    header = request.headers.get("authorization", "")
    if header.startswith("Basic "):
        try:
            user, _, pwd = base64.b64decode(header[6:]).decode().partition(":")
        except Exception:
            user = pwd = ""
        if secrets.compare_digest(user, config.APP_USER) and secrets.compare_digest(pwd, config.APP_PASSWORD):
            return await call_next(request)
    return JSONResponse({"detail": "unauthorized"}, status_code=401,
                        headers={"WWW-Authenticate": 'Basic realm="hopnato-data"'})


@app.get("/healthz")
def healthz():
    return {"ok": config.DB_PATH.exists(), "db": str(config.DB_PATH)}


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")
