# Stage 1: Builder
FROM python:3.11-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

ENV UV_PYTHON_DOWNLOADS=never

COPY pyproject.toml uv.lock ./

RUN uv sync --locked --no-dev --no-install-project

COPY README.md ./
COPY src/ ./src/

RUN uv sync --locked --no-dev


# Stage 2: Runtime
FROM python:3.11-slim AS runtime

WORKDIR /app

COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app/src /app/src

RUN groupadd --system app \
    && useradd --system --gid app --no-create-home app

USER app

EXPOSE 8000

CMD ["/app/.venv/bin/uvicorn", "recsys.api.main:app", "--host", "0.0.0.0", "--port", "8000"]