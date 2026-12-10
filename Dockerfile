FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY pyproject.toml README.md ./
COPY backend ./backend
RUN pip install --upgrade pip && pip install .

COPY config ./config
COPY data ./data

RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

ENV SUPPORTIQ_DATA_DIR=/app/data/demo \
    SUPPORTIQ_TENANT_CONFIG_DIR=/app/config/tenants

EXPOSE 8000
CMD ["uvicorn", "supportiq.main:app", "--host", "0.0.0.0", "--port", "8000"]
