"""FastAPI entry point.

Run locally:  uvicorn supportiq.main:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI

from supportiq import __version__
from supportiq.api.routes import health
from supportiq.core.config import get_settings
from supportiq.core.logging import configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(
        title="SupportIQ API",
        version=__version__,
        description="Multi-tenant AI customer support platform.",
    )
    app.include_router(health.router)
    return app


app = create_app()
