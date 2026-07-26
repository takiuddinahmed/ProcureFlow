
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    print("[DEBUG]: ProcureFlow api is starting")

    yield

    print("[DEBUG]: ProcureFlow api is stopping")

app = FastAPI(
    title="ProcureFlow",
    lifespan=lifespan
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to ProcureFlow"}