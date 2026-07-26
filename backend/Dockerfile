FROM python:3.13-slim AS base

# Prevent Python from writing .pyc files.
ENV PYTHONDONTWRITEBYTECODE=1

# Send Python output directly to container logs.
ENV PYTHONUNBUFFERED=1

# Make uv copy files rather than hard-linking across Docker filesystems.
ENV UV_LINK_MODE=copy

WORKDIR /app

# Pin uv in a real project rather than always using latest.
COPY --from=ghcr.io/astral-sh/uv:0.8.14 /uv /uvx /bin/

# Dependency files are copied separately so Docker can cache this layer.
COPY pyproject.toml ./

# Generate a lock file and install dependencies.
RUN --mount=type=cache,target=/root/.cache/uv \
    uv lock && \
    uv sync --frozen --no-install-project

# Copy application source.
COPY app ./app
COPY tests ./tests

# Install the local project itself.
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]