.PHONY: help build up down logs shell migrate test style types clean

help:
	@echo "CRAMMERS Assessment Engine - Available commands:"
	@echo "  build     - Build Docker containers"
	@echo "  up        - Start containers in background"
	@echo "  down      - Stop and remove containers"
	@echo "  logs      - Show container logs"
	@echo "  shell     - Open shell in app container"
	@echo "  migrate   - Run database migrations"
	@echo "  test      - Run tests"
	@echo "  style     - Run code style checks"
	@echo "  types     - Run type checks"
	@echo "  clean     - Clean up containers and volumes"

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

shell:
	docker-compose exec app bash

migrate:
	alembic upgrade head

runserver:
	uvicorn main.app:app --host 0.0.0.0 --port 5000 --reload

runserver_docker:
	uvicorn main.app:app --host 0.0.0.0 --port 5000

style:
	flake8 main tests

types:
	mypy main

test:
	pytest tests/ -v

clean:
	docker-compose down -v
	docker system prune -f