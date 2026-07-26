import asyncio
from typing import Any


async def example_job(
    ctx: dict[str, Any],
    message: str
):

    await asyncio.sleep(1)
    print(f"INFO: Processed message: {message}")

    return message

class WorkerSettings:
    functions = [example_job]