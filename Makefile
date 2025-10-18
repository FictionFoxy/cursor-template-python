# Makefile for Python Template Project
# Provides convenient commands for common development tasks

.PHONY: help install test test-unit test-integration lint format type-check clean setup pre-commit run

# Default target
help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Setup and installation
setup: ## Run the automated setup script
	python setup.py

install: ## Install dependencies
	uv sync --dev

# Testing
test: ## Run all tests
	uv run pytest

test-unit: ## Run unit tests only
	uv run pytest tests/unit/ -v

test-integration: ## Run integration tests only
	uv run pytest tests/integration/ -v

test-coverage: ## Run tests with coverage report
	uv run pytest --cov=src/python_template --cov-report=html --cov-report=term-missing

# Code quality
lint: ## Run linting checks
	uv run ruff check src/ tests/

format: ## Format code with black and isort
	uv run black src/ tests/
	uv run isort src/ tests/

format-check: ## Check code formatting without making changes
	uv run black --check src/ tests/
	uv run isort --check-only src/ tests/

type-check: ## Run type checking with mypy
	uv run mypy src/

# Pre-commit
pre-commit: ## Run pre-commit hooks on all files
	uv run pre-commit run --all-files

pre-commit-install: ## Install pre-commit hooks
	uv run pre-commit install

# Development
run: ## Run the main application
	uv run python -m python_template.main

# Cleanup
clean: ## Clean up temporary files and directories
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".coverage" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type d -name "dist" -exec rm -rf {} +
	find . -type d -name "build" -exec rm -rf {} +

# Documentation
docs: ## Build documentation (if using MkDocs)
	uv run mkdocs build

docs-serve: ## Serve documentation locally
	uv run mkdocs serve

# Security
security: ## Run security checks
	uv run safety check
	uv run bandit -r src/

# All checks
check-all: format-check lint type-check test ## Run all code quality checks

# Development workflow
dev-setup: setup install pre-commit-install ## Complete development setup
	@echo "Development environment ready!"

# CI/CD simulation
ci: check-all test-coverage security ## Run all CI checks
