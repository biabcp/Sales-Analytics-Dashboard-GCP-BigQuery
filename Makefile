.PHONY: install install-dev lint test run

install:
	python -m pip install -e .

install-dev:
	python -m pip install -e .[dev]

lint:
	ruff check src tests

test:
	pytest -q

run:
	sales-analytics run-metrics
