
from app.shared.database.dependencies import RawConnectionDependency
from app.shared.database.dependencies import SessionDependency
from app.shared.database.dependencies import get_raw_connection
from fastapi import APIRouter, Request


router = APIRouter()


@router.get("/health")
async def health(request: Request, connection: RawConnectionDependency):


    postgres_ok = False
    redis_ok = False 

    try:
        await connection.execute("SELECT 1")

        postgres_ok = True 
    except Exception as e:
        print(e)
        pass

    try:
        await request.app.state.container.redis.client.ping()
        redis_ok = True 
    except Exception:
        pass

    return {
        "status": "ok" if postgres_ok and redis_ok else "error",
        "postgres": "ok" if postgres_ok else "error",
        "redis": "ok" if redis_ok else "error"
    }
