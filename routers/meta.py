from fastapi import APIRouter, HTTPException

from .. import config, db, registry

router = APIRouter(prefix="/api", tags=["meta"])


@router.get("/health")
def health():
    try:
        c = db.counts()
        return {"status": "ok", "counts": c, "freshness": db.freshness(),
                "tables": list(registry.TABLES)}
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=str(e))


@router.get("/meta")
def meta():
    return {"app": config.APP_NAME, "refresh_seconds": config.REFRESH_SECONDS,
            "tables": [{"name": k, "title": v["title"],
                        "columns": [{"key": c, "label": l, "align": a} for c, l, a in v["columns"]]}
                       for k, v in registry.TABLES.items()]}


@router.get("/checks")
def checks():
    return {"checks": db.latest_checks()}
