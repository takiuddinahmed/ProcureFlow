from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from collections.abc import AsyncGenerator

import asyncpg

class RawDatabase:

    def __init__(self, dsn: str) -> None:
        self.dsn = dsn
        self.pool: asyncpg.Pool | None = None

    async def connect(self) -> None:
        print("\033[34m[INFO]:\033[0m Connecting to PostgreSQL...", end=" ")

        self.pool = await asyncpg.create_pool(
            dsn=self.dsn,
            min_size=2,
            max_size=10,
            command_timeout=30
            )

        print("\033[32m✓\033[0m")

    async def disconnect(self) -> None:
        if self.pool:
            await self.pool.close()
            print("\033[34m[INFO]:\033[0m Disconnected from PostgreSQL.")


    @asynccontextmanager
    async def acquire(self) -> AsyncGenerator[asyncpg.Pool]:
        if self.pool is None:
            raise RuntimeError("Database not connected")

        async with self.pool.acquire() as conn:
            yield conn
    
    @asynccontextmanager
    async def transaction(self,) -> AsyncGenerator[asyncpg.Connection]:
        if self.pool is None:
            raise RuntimeError("Database not connected")
            
        async with self.pool.acquire() as connection:
            async with connection.transaction():
                yield connection