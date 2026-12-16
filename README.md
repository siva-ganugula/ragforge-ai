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

API docs: http://localhost:8000/docs

## Docker setup
| File | Purpose |
|---|---|
| `Dockerfile` | Multi-stage build: dependencies are installed with uv in a builder stage, then only the virtual environment and app code are copied into a clean `python:3.12-slim` image |
| `.dockerignore` | Keeps `.git`, `.venv`, `.env` and caches out of the image |
| `compose.yml` | Runs the `api` service on port 8000 with a health check |

The final image contains no build tools, so it is smaller and safer to run.

### Useful Docker commands
```bash
docker images ragforge-api    # image size
docker compose logs api       # container logs
docker compose down           # stop and remove containers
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
├── api/             # endpoints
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

## Contributing
- Never push directly to `main`.
- Create a branch: `feature/<short-name>`, `fix/<short-name>` or `docs/<short-name>`.
- Open a pull request and get one approval before merging.