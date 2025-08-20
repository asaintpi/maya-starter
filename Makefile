.PHONY: install dev test lint format typecheck precommit

install:
	python -m pip install -e .[dev]

dev:
	uvicorn app.main:app --reload

test:
	pytest

lint:
	ruff check . && black --check .

format:
	ruff check --fix . || true
	black .

typecheck:
	mypy src

precommit:
	pre-commit install
