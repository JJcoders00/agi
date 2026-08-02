.PHONY: setup test lint format typecheck docs clean

setup:
	uv venv
	uv pip install -e ".[dev]"

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .

typecheck:
	uv run mypy src/

check: lint typecheck test

docs:
	uv run mkdocs serve

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage
	rm -rf runs/ outputs/ multirun/
	rm -rf site/
	find . -type d -name "__pycache__" -exec rm -r {} +
