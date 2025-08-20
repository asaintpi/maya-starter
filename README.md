# Maya Starter — FastAPI + Tests + Lint + CI

**User story 1:** As a developer, I can run the service locally and see `/health` return `{"status": "ok"}`.

## Quick start

### With venv + pip
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -U pip
python -m pip install -e .[dev]
pre-commit install
pytest
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/health — expect `{ "status": "ok" }`.

## Make targets
```bash
make install   # pip install -e .[dev]
make test      # run tests
make lint      # ruff check + black --check
make format    # ruff --fix + black
make typecheck # mypy
make dev       # run uvicorn
```

## Next steps
- Add `/whoami` endpoint (test-first).
- Week 4: add `/notes` + request/response models.
- Week 5–6: wire PostgreSQL + Redis.
