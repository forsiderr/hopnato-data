from fastapi import APIRouter, HTTPException, Query

from .. import config, db, registry

router = APIRouter(prefix="/api/tables", tags=["tables"])


@router.get("")
def list_tables():
    return {"tables": [{"name": k, "title": v["title"], "order": v["order"]} for k, v in registry.TABLES.items()]}


@router.get("/{name}")
def rows(name: str, q: str = "", page: int = Query(1, ge=1),
         size: int | None = Query(None, ge=1), sort: str | None = None, direction: str = "asc"):
    try:
        return db.table_rows(name, q=q, page=page, size=size, sort=sort, direction=direction)
    except KeyError:
        raise HTTPException(status_code=404, detail=f"neznámá tabulka: {name}")
