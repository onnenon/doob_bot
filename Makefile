.PHONY: sync run lint format typecheck test check

sync:
	uv sync --locked --dev

run:
	uv run --env-file .env doob-bot

lint:
	uv run ruff check .

format:
	uv run ruff format .

typecheck:
	uv run ty check

test:
	uv run coverage run --source doob_bot -m pytest
	uv run coverage report

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run ty check
	uv run pytest
