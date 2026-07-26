
from fastapi import APIRouter, Request


router = APIRouter()


@router.get("/health")
async def health(request: Request):


    container = request.app.state.container

    postgres_ok = False
    redis_ok = False 

    try:
        async with container.postgres.acquire() as conn:
            await conn.execute("SELECT 1")

        postgres_ok = True 
    except Exception as e:
        print(e)
        pass

    try:
        await container.redis.client.ping()
        redis_ok = True 
    except Exception:
        pass

    return {
        "status": "ok" if postgres_ok and redis_ok else "error",
        "postgres": "ok" if postgres_ok else "error",
        "redis": "ok" if redis_ok else "error"
    }
