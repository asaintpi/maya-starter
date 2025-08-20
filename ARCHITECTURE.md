# ARCHITECTURE

Initial scope: single FastAPI service.

- Entry: `src/app/main.py`
- Testing: `pytest` with `TestClient`
- Quality: ruff (lint), black (format), mypy (--strict)
- CI: GitHub Actions (lint + typecheck + tests)

Week 4 will add domain models and endpoints.
