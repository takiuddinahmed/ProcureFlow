from app.shared.postgres import Database
from app.shared.redis import RedisClient



class Container:
    def __init__(self, postgres_dsn: str, redis_dsn: str):
        self.postgres = Database(postgres_dsn)
        self.redis = RedisClient(redis_dsn)


    async def startup(self) -> None:
        await self.postgres.connect()
        await self.redis.connect()


    async def shutdown(self) -> None:
        await self.postgres.disconnect()
        await self.redis.disconnect()

