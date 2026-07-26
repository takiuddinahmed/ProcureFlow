from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.shared.config import Config


class OrmDatabase:
    def __init__(self, dsn: str, app_debug=False) -> None:
        dsn = dsn.split("://")[1]

        sqlalchemy_dsn = f"postgresql+asyncpg://{dsn}"
        self.engine: AsyncEngine = create_async_engine(
            sqlalchemy_dsn,
            echo=app_debug,
            pool_pre_ping=True,
            pool_size=2,
            max_overflow=10,
        )

        self.session_factory = async_sessionmaker(
            bind=self.engine,
            class_=AsyncSession,
            autoflush=False,
            expire_on_commit=False,
        )

    async def disconnect(self) -> None:
        await self.engine.dispose()