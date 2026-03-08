
# Hybrid Coach Platform (Poetry)

FastAPI backend for a hybrid athlete AI coach.

Features:
- JWT authentication
- user scoped data
- endurance + strength logging
- injury context
- weekly AI coach review
- rule based warnings
- optional Ollama LLM

## Setup

Install poetry:

```
pip install poetry
```

Install dependencies:

```
poetry install
```

Run dev server:

```
poetry run uvicorn app.main:app --reload
```

Run with docker:

```
docker compose up --build
```

Run migrations:

```
poetry run alembic upgrade head
```

Open API docs:

```
http://localhost:8000/docs
```
