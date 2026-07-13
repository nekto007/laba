.PHONY: check format
check:
	uv run pytest
	uv run mypy src
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff format .