from __future__ import annotations

from fastapi import APIRouter

from supportiq import __version__
from supportiq.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    settings = get_settings()
    return {"status": "ok", "service": settings.app_name, "version": __version__}
