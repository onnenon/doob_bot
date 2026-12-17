# List available recipes
default:
    @just --list

# Sync locked dependencies including dev tools
sync:
    uv sync --locked --dev

# Run the Discord bot using .env
run:
    uv run --env-file .env doob-bot

# Lint with ruff
lint:
    uv run ruff check .

# Format with ruff
format:
    uv run ruff format .

# Typecheck with ty
typecheck:
    uv run ty check

# Run tests with coverage report
test:
    uv run coverage run --source doob_bot -m pytest
    uv run coverage report

# Run all CI checks locally
check:
    uv run ruff check .
    uv run ruff format --check .
    uv run ty check
    uv run pytest

# Build sdist and wheel
build:
    uv build
