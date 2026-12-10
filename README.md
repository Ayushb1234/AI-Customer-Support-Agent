# SupportIQ

A configurable, multi-tenant AI customer support platform: one agent engine, many businesses.

Status: Phase 0 (foundation). See `docs/architecture.md`.

## Quick start (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn supportiq.main:app --reload
```

Open http://127.0.0.1:8000/health and http://127.0.0.1:8000/docs

```powershell
pytest -q
ruff check .
```
