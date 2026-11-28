"""Přístup k databázi — jen čtení, jen přes registry."""
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import config, registry


def connect() -> sqlite3.Connection:
    if not config.DB_PATH.exists():
        raise FileNotFoundError(f"databáze nenalezena: {config.DB_PATH}")
    conn = sqlite3.connect(f"file:{config.DB_PATH}?mode=ro", uri=True, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def _scalar(cur, sql: str, params: tuple = ()) -> Any:
    row = cur.execute(sql, params).fetchone()
    return row[0] if row else None


def counts() -> dict:
    with connect() as conn:
        cur = conn.cursor()
        names = [r[0] for r in cur.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        return {n: _scalar(cur, f"SELECT COUNT(*) FROM {n}") for n in names}


def freshness() -> dict:
    st = config.DB_PATH.stat() if config.DB_PATH.exists() else None
    with connect() as conn:
        cur = conn.cursor()
        meta = {r["k"]: r["v"] for r in cur.execute("SELECT k, v FROM meta")} \
            if _scalar(cur, "SELECT COUNT(*) FROM sqlite_master WHERE name='meta'") else {}
    return {
        "db_path": str(config.DB_PATH),
        "db_bytes": st.st_size if st else 0,
        "db_mtime": datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(timespec="seconds") if st else None,
        "built_at": meta.get("built_at"),
        "snapshot_date": meta.get("snapshot_date"),
        "source": "sqlite (read-only)",
    }


def table_rows(name: str, q: str = "", page: int = 1, size: int | None = None,
               sort: str | None = None, direction: str = "asc") -> dict:
    spec = registry.spec(name)
    if not spec:
        raise KeyError(name)
    cols = registry.column_names(name)
    size = min(size or config.DEFAULT_PAGE_SIZE, config.MAX_PAGE_SIZE)
    page = max(page, 1)
    where, params = "", []
    if q.strip() and spec["search"]:
        like = f"%{q.strip()}%"
        clauses = [f"CAST({c} AS TEXT) LIKE ?" for c in spec["search"] if c in cols]
        where = " WHERE (" + " OR ".join(clauses) + ")"
        params = [like] * len(clauses)
    order = spec["order"]
    if sort and sort in cols:
        order = f"{sort} {'DESC' if direction.lower() == 'desc' else 'ASC'}"
    with connect() as conn:
        cur = conn.cursor()
        total = _scalar(cur, f"SELECT COUNT(*) FROM {name}{where}", tuple(params))
        rows = cur.execute(
            f"SELECT {', '.join(cols)} FROM {name}{where} ORDER BY {order} LIMIT ? OFFSET ?",
            tuple(params) + (size, (page - 1) * size)).fetchall()
    return {
        "table": name, "title": spec["title"], "total": total, "page": page, "size": size,
        "pages": max(1, -(-(total or 0) // size)),
        "columns": [{"key": c, "label": lab, "align": al} for c, lab, al in spec["columns"]],
        "rows": [dict(r) for r in rows],
    }


def latest_checks() -> list[dict]:
    with connect() as conn:
        cur = conn.cursor()
        rows = cur.execute(
            """SELECT k.check_name, k.value, k.expected, k.status, k.note, k.checked_at
               FROM kvalita k
               WHERE k.checked_at = (SELECT MAX(checked_at) FROM kvalita x WHERE x.check_name = k.check_name)
               ORDER BY k.status DESC, k.check_name""").fetchall()
    return [dict(r) for r in rows]
