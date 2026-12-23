# LensAI

LLM observability platform: track cost, tokens, latency and agent traces of LLM calls in real time.

🚧 **Work in progress.** Current milestone: walking skeleton (FastAPI, React and PostgreSQL connected end to end).

## Architecture

![Architecture](docs/lensai-architecture.png)

## Tech stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3.12, FastAPI, SQLAlchemy 2, psycopg 3, pydantic-settings |
| Frontend | React 19, TypeScript, Vite |
| Database | PostgreSQL 17 (Docker Compose) |
| Tooling | uv, Ruff, pytest, ESLint |

## Getting started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [uv](https://docs.astral.sh/uv/) (Python)
- Node.js 20+ and npm

### 1. Configure environment variables

```bash
cp .env.example .env
cp frontend/.env.example frontend/.env.local
```

### 2. Start the database

```bash
docker compose up -d
docker compose ps   # wait for "healthy"
```

### 3. Start the backend

```bash
cd backend
uv sync
uv run fastapi dev src/lensai_backend/main.py
```

API: http://127.0.0.1:8000 · Interactive docs: http://127.0.0.1:8000/docs

### 4. Start the frontend

In a new terminal:

```bash
cd frontend
npm install
npm run dev
```

App: http://localhost:5173

## Running tests and linting

```bash
cd backend
uv run pytest -v
uv run ruff check .
```

## API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/health` | Returns `200` when the API and database are up, `503` when the database is unavailable |

## Design decisions

Architecture decisions are recorded as ADRs in [`docs/adr`](docs/adr).