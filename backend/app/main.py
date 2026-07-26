
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.shared.config import get_config
from app.shared.container import Container


config = get_config()

container = Container(
    postgres_dsn=config.postgres_dsn,
    redis_dsn=config.redis_dsn
)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    print("\033[34m[INFO]:\033[0m ProcureFlow api is starting")
    await container.startup()

    app.state.container = container

    print("\033[32m✓\033[0m ProcureFlow api is running")

    yield

    print("\033[34m[INFO]:\033[0m ProcureFlow api is stopping")
    await container.shutdown()

app = FastAPI(
    title="ProcureFlow",
    lifespan=lifespan
)

from app.api.health import router

app.include_router(router)


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to ProcureFlow"}