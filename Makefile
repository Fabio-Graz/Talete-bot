.PHONY: help install install-dev setup test lint clean

help:
	@echo "Talete-bot Makefile"
	@echo ""
	@echo "Available commands:"
	@echo "  install     Install dependencies"
	@echo "  install-dev Install in development mode"
	@echo "  setup       Set up development environment"
	@echo "  test        Run tests"
	@echo "  lint        Run code style checks"
	@echo "  clean       Clean up temporary files"

install:
	pip install -r requirements.txt

install-dev: install
	pip install -e .

setup: install-dev
	cp .env.example .env
	@echo "Please edit .env file with your configuration"

test:
	PYTHONPATH=src pytest tests/ -v

lint:
	black --check src/ tests/ scripts/
	flake8 src/ tests/ scripts/
	mypy src/

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache .mypy_cache
