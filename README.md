# RAGForge Backend

FastAPI backend for a production-style RAG (retrieval-augmented generation) system.

## Requirements
- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

## Run locally (without Docker)
```bash
uv sync
uv run uvicorn app.main:app --reload
```
The app expects PostgreSQL on `localhost:5432`. Start only the database with:
```bash
docker compose up -d postgres
```

## Run with Docker
```bash
docker compose up --build -d
docker compose ps
```
Stop it with:
```bash
docker compose down
```

## Check it works
```bash
curl http://localhost:8000/api/v1/health
```
Expected response: `{"status":"ok"}`

Database check:
```bash
curl http://localhost:8000/api/v1/health/db
```
Expected response: `{"status":"ok","database":"ok"}`. If PostgreSQL is unreachable, the endpoint returns `503`.

API docs: http://localhost:8000/docs

## Docker setup
| File | Purpose |
|---|---|
| `Dockerfile` | Multi-stage build: dependencies are installed with uv in a builder stage, then only the virtual environment and app code are copied into a clean `python:3.12-slim` image |
| `.dockerignore` | Keeps `.git`, `.venv`, `.env` and caches out of the image |
| `compose.yml` | Runs the `api` and `postgres` services with health checks. The API starts only after PostgreSQL is healthy |

The final image contains no build tools, so it is smaller and safer to run.

### Database
PostgreSQL 16 runs as the `postgres` service (development credentials, local only):

| Setting | Value |
|---|---|
| Host | `localhost` (from your Mac) or `postgres` (from other containers) |
| Port | `5432` |
| User / DB | `ragforge` / `ragforge` |

Data is stored in the named volume `postgres_data`, so it survives `docker compose down`. To delete the data, run `docker compose down -v`.

Open a SQL shell:
```bash
docker compose exec postgres psql -U ragforge -d ragforge
```



### Search (OpenSearch)

OpenSearch 2.19 runs as the `opensearch` service on a single node. Security is disabled, so use it for **local development only**.

| Setting | Value |
|---|---|
| Host | `localhost` (from your Mac) or `opensearch` (from other containers) |
| Port | `9200` |
| Data | Named volume `opensearch_data` |

```bash
curl "http://localhost:9200/_cluster/health?pretty"
```
A `yellow` status is normal on a single node (replica shards have no second node to go to).

### OpenSearch Dashboards (web UI)

Dashboards runs as the `opensearch-dashboards` service and starts after OpenSearch is healthy.

| Setting | Value |
|---|---|
| URL | http://localhost:5601 |
| Run queries | Menu → Management → **Dev Tools** |

Example in Dev Tools:
```
GET _cluster/health
```

### Useful Docker commands
```bash
docker images ragforge-api    # image size
docker compose logs api       # container logs
docker compose down           # stop and remove containers (data is kept)
```

## Tests and linting
```bash
uv run pytest
uv run ruff check .
```

## Project structure
```
app/
├── main.py          # creates the FastAPI app
├── config.py        # settings from .env
├── db.py            # database connection check
├── api/             # endpoints (health, health/db)
├── ingestion/       # fetching and parsing documents
├── rag/             # retrieval and answer generation
├── embeddings.py
└── vectorstore.py
tests/
Dockerfile
compose.yml
```

## Configuration
Copy the example file and fill in your values. Never commit `.env`.
```bash
cp .env.example .env
```

| Variable | Purpose | Default |
|---|---|---|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://ragforge:ragforge_dev@localhost:5432/ragforge` |

In Docker, `compose.yml` sets `DATABASE_URL` to use the host `postgres`.

## Contributing
- Never push directly to `main`.
- Create a branch: `feature/<short-name>`, `fix/<short-name>` or `docs/<short-name>`.
- Open a pull request and get one approval before merging.