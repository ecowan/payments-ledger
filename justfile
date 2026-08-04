install:
    uv sync --all-groups

test:
    uv run pytest tests/ -v

lint:
    uv run flake8 src/ tests/

run:
    uv run python -m ledger

clean:
    find . -type d -name __pycache__ -exec rm -rf {} +
    rm -rf .pytest_cache
