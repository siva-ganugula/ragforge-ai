from fastapi import APIRouter, HTTPException

from app.db import check_database
from app.search import check_opensearch

router = APIRouter(prefix="/api/v1", tags=["health"])


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


@router.get("/health/db")
def health_db() -> dict:
    if not check_database():
        raise HTTPException(status_code=503, detail="database unavailable")
    return {"status": "ok", "database": "ok"}


@router.get("/health/opensearch")
def health_opensearch():
    if not check_opensearch():
        raise HTTPException(status_code=503, detail="opensearch unavailable")
    return {"status": "ok", "opensearch": "ok"}