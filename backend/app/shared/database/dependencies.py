
from collections.abc import AsyncGenerator
from typing import Annotated

import asyncpg
from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.container import Container


def get_container(request: Request) -> Container:
    return request.app.state.container


async def get_session(
    databases: Annotated[Container, Depends(get_container)],
) -> AsyncGenerator[AsyncSession]:
    async with databases.orm.session_factory() as session:
        yield session


async def get_raw_connection(
    container: Annotated[Container, Depends(get_container)],
) -> AsyncGenerator[asyncpg.Connection]:
    async with container.raw.acquire() as connection:
        if not connection:
            raise RuntimeError("Connection not acquired")
        yield connection


SessionDependency = Annotated[AsyncSession, Depends(get_session)]

RawConnectionDependency = Annotated[
    asyncpg.Connection,
    Depends(get_raw_connection),
]