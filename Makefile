.PHONY: help install test lint format type-check clean build publish docs dev

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  \\033[36m%-15s\\033[0m %s\\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install dependencies (dev and doc groups)
	uv sync

dev: install ## Install development dependencies
	uv run pre-commit install

test: ## Run tests with coverage
	uv run pytest --cov=rite --cov-report=term-missing --cov-report=html tst/

test-fast: ## Run tests without coverage
	uv run pytest tst/

lint: ## Run linters
	uv run flake8 src/ --max-line-length=88 --extend-ignore=E203,W503
	uv run isort --check-only --profile black src/
	uv run black --check src/

format: ## Format code with black and isort
	uv run black src/ tst/
	uv run isort --profile black src/ tst/

type-check: ## Run type checking with mypy
	uv run mypy src/rite --ignore-missing-imports

clean: ## Clean build artifacts and cache
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	find . -type f -name '*.pyo' -delete

build: clean ## Build distribution packages
	uv build

publish: build ## Publish to PyPI (token in UV_PUBLISH_TOKEN)
	uv publish

publish-test: build ## Publish to Test PyPI
	uv publish --publish-url https://test.pypi.org/legacy/

docs: ## Build documentation
	uv run mkdocs build

docs-serve: ## Serve documentation locally
	uv run mkdocs serve

pre-commit: ## Run pre-commit hooks on all files
	uv run pre-commit run --all-files

update: ## Update dependencies
	uv lock --upgrade
	uv sync

lock: ## Update uv.lock without upgrading
	uv lock

check: lint type-check test ## Run all checks (lint, type-check, test)

.DEFAULT_GOAL := help
