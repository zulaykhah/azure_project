.PHONY: help install install-dev test test-unit test-integration lint format clean docs run-dev

help:
	@echo "Azure VM Management - Available Commands"
	@echo "=========================================="
	@echo "make install              - Install dependencies"
	@echo "make install-dev          - Install dev dependencies"
	@echo "make test                 - Run all tests"
	@echo "make test-unit            - Run unit tests only"
	@echo "make test-integration     - Run integration tests"
	@echo "make lint                 - Run linters"
	@echo "make format               - Format code with black and isort"
	@echo "make clean                - Remove build artifacts"
	@echo "make docs                 - Generate documentation"
	@echo "make run-dev              - Run development server"
	@echo "make help                 - Show this help message"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install -e .

test:
	pytest tests/ -v --cov=src --cov-report=html

test-unit:
	pytest tests/unit/ -v --cov=src

test-integration:
	pytest tests/integration/ -v

lint:
	flake8 src/ tests/
	mypy src/ --ignore-missing-imports
	black --check src/ tests/

format:
	black src/ tests/
	isort src/ tests/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +

docs:
	cd docs && make html

run-dev:
	python -m src.cli --help

.DEFAULT_GOAL := help
