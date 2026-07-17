.PHONY: install train test lint format typecheck check clean

install:
	python -m pip install -e ".[dev]"

train:
	rootlens train --config configs/baseline.yaml

test:
	pytest

lint:
	ruff check src tests

format:
	ruff format src tests
	ruff check --fix src tests

typecheck:
	mypy

check: lint typecheck test

clean:
	rm -rf .coverage .mypy_cache .pytest_cache .ruff_cache htmlcov

