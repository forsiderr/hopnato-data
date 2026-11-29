"""Příjem databáze z ingestu. Jediný zapisovací endpoint, chráněný tokenem."""
import gzip
import os
import shutil
import sqlite3
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from fastapi import APIRouter, Header, HTTPException, Request

from .. import config

router = APIRouter(prefix="/api/sync", tags=["sync"])


def _check_token(token: str | None):
    if not config.SYNC_TOKEN:
        raise HTTPException(status_code=503, detail="SYNC_TOKEN není nastaven")
    if token != config.SYNC_TOKEN:
        raise HTTPException(status_code=401, detail="neplatný token")


@router.get("/status")
def status():
    st = config.DB_PATH.stat() if config.DB_PATH.exists() else None
    return {
        "db_path": str(config.DB_PATH),
        "db_bytes": st.st_size if st else 0,
        "db_mtime": datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(timespec="seconds") if st else None,
        "accepts": "application/gzip (sqlite)",
    }


@router.post("/upload")
async def upload(request: Request, x_sync_token: str | None = Header(default=None)):
    _check_token(x_sync_token)
    raw = await request.body()
    if not raw:
        raise HTTPException(status_code=400, detail="prázdné tělo")
    try:
        data = gzip.decompress(raw)
    except OSError:
        data = raw
    if not data.startswith(b"SQLite format 3"):
        raise HTTPException(status_code=400, detail="to není SQLite soubor")

    tmp = Path(tempfile.mkstemp(suffix=".db", dir=str(config.DB_PATH.parent))[1])
    tmp.write_bytes(data)
    try:
        conn = sqlite3.connect(f"file:{tmp}?mode=ro", uri=True)
        objects = {r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type IN ('table','view')")}
        if "produkt" not in objects:
            raise HTTPException(status_code=400, detail="v souboru chybí produkt (tabulka nebo view)")
        if any(name.startswith("stg_") or name == "beh" for name in objects):
            raise HTTPException(status_code=400, detail="soubor obsahuje stg_ nebo beh, to sem nepatří")
        count = conn.execute("SELECT COUNT(*) FROM produkt").fetchone()[0]
        conn.close()
    except sqlite3.DatabaseError as e:
        tmp.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail=f"poškozená databáze: {e}")

    backup = config.DB_PATH.with_suffix(".db.bak")
    if config.DB_PATH.exists():
        shutil.copy2(config.DB_PATH, backup)
    os.replace(tmp, config.DB_PATH)
    return {"ok": True, "produkt": count, "bytes": len(data),
            "stored_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
