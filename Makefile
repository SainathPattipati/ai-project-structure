.PHONY: install test lint format train evaluate serve docker-build clean

install:
	pip install -e ".[dev]"

test:
	pytest tests -v --cov=src

lint:
	ruff check src tests
	black --check src tests
	isort --check-only src tests
	mypy src

format:
	black src tests
	isort src tests
	ruff check --fix src tests

train:
	python -m src.training.train

evaluate:
	python -m src.evaluation.evaluate

serve:
	python -m src.api.app

docker-build:
	docker build -t ai-project:latest .

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.py[cod]" -delete
	rm -rf .pytest_cache .mypy_cache .ruff_cache
	rm -rf build dist *.egg-info
