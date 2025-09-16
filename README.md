FastAPI Example Todo Application
====================

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://github.com/tiangolo/fastapi)

[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Checked with mypy](http://www.mypy-lang.org/static/mypy_badge.svg)](http://mypy-lang.org/)
[![Imports: isort](https://img.shields.io/badge/%20imports-isort-%231674b1?style=flat&labelColor=ef8336)](https://pycqa.github.io/isort/)
[![Pre-commit: enabled](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white&style=flat)](https://github.com/pre-commit/pre-commit)

FastAPI example ToDo Application with user authentication.

### Stack:
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker

Configuration
--------------

Replace `.env.example` with real `.env`, changing placeholders (initially, you can just rename `.env.example` to `.env`).

```
SECRET_KEY=changeme
POSTGRES_PORT=5432
POSTGRES_DB=templatedb
POSTGRES_PASSWORD=postgres
POSTGRES_USER=postgres
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/templatedb
```

Build and run docker container

    $ docker compose up -d --build

Stop project in Docker:

    $ docker compose down

## Register user:

    $ curl -X 'POST' \
        'http://0.0.0.0:5000/api/v1/user' \
        -H 'accept: application/json' \
        -H 'Content-Type: application/json' \
        -d '{
            "username": "test-user",
            "email": "test@test.com",
            "full_name": "Test Test",
            "password": "weakpassword"
        }'

If everything is fine, check this endpoint:

    $ curl -X "GET" http://0.0.0.0:5000/api/v1/status

Expected result:

```
{
  "success": true,
  "version": "<version>",
  "message": "FastAPI Todo Application"
}
```


Web routes
----------
All routes are available on ``/`` or ``/redoc`` paths with Swagger or ReDoc.


Project structure
-----------------
Files related to application are in the ``main`` directory.
Application parts are:
```text
main
├── __init__.py
├── api
│   ├── __init__.py
│   └── v1
│       ├── __init__.py
│       ├── router.py
│       └── routes
│           ├── __init__.py
│           ├── status.py
│           ├── tasks.py
│           └── user.py
├── app.py
├── core
│   ├── __init__.py
│   ├── config.py
│   ├── dependencies.py
│   ├── exceptions.py
│   ├── logging.py
│   ├── security.py
│   └── settings
│       ├── __init__.py
│       ├── app.py
│       └── base.py
├── db
│   ├── __init__.py
│   ├── base.py
│   ├── base_class.py
│   ├── migrations
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions
│   │       └── dfb75cfbf652_create_tables.py
│   ├── repositories
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── tasks.py
│   │   └── users.py
│   └── session.py
├── models
│   ├── __init__.py
│   ├── task.py
│   └── user.py
├── schemas
│   ├── __init__.py
│   ├── response.py
│   ├── status.py
│   ├── tasks.py
│   └── user.py
├── services
│   ├── __init__.py
│   └── user.py
└── utils
    ├── __init__.py
    └── tasks.py
```

Development
-------------
Set up the VS Code IDE for debugging inside container:

1. Install "Docker" and "Dev Containers" extensions in vscode. "Docker" tab will appear.
2. Click the "Docker" tab. You will see all docker images and docker containers.
3. Right click on to-fastapi-template-app-app docker and click "Attach Visual Studio Code". A new vscode window will appear and it may take several minutes to complete.
4. You are now in full development mode of vizsciflow inside a docker container. You can copy .vscode/launch.json from outside to .vscode/launch.json inside to-fastapi-template-app-app and debug.
5. This step is for those who don't use vscode IDE. Without vscode step, you can change code and view the effect, but you can't debug. And if you change .env file, you have to down the docker containers and up again like below:

```
$ docker-compose down
$ docker-compose up -d
```