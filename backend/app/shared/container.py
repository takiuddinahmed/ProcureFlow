
from app.shared.database.orm import OrmDatabase
from app.shared.database.raw import RawDatabase
from app.shared.redis import RedisClient



class Container:
    def __init__(self, postgres_dsn: str, redis_dsn: str, app_debug: bool=False):
        self.orm = OrmDatabase(postgres_dsn, app_debug)
        self.raw = RawDatabase(postgres_dsn)
        self.redis = RedisClient(redis_dsn)


    async def startup(self) -> None:
        await self.raw.connect()
        await self.redis.connect()


    async def shutdown(self) -> None:
        await self.orm.disconnect()
        await self.raw.disconnect()
        await self.redis.disconnect()

