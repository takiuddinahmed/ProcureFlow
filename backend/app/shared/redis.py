from redis.asyncio import Redis

class RedisClient:

    def __init__(self, dsn: str) -> None:
        self.dsn = dsn
        self.client: Redis | None = None

    async def connect(self) -> None:
        print("\033[34m[INFO]:\033[0m Connecting to Redis...", end=" ")

        self.client = await Redis.from_url(self.dsn, decode_responses=True)

        await self.client.ping()

        print("\033[32m✓\033[0m")

    async def disconnect(self) -> None:
        if self.client:
            await self.client.close()
            print("\033[34m[INFO]:\033[0m Disconnected from Redis.")