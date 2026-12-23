.PHONY: setup lint test

setup:
	uv sync --locked
	uv run pre-commit install

# pre-commit only sees files that Git tracks or has staged.
lint:
	uv run pre-commit run --all-files --show-diff-on-failure

test:
	uv run pytest
