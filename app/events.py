import asyncio
import json
from fastapi import APIRouter, Header
from starlette.concurrency import run_in_threadpool
from starlette.responses import StreamingResponse
from .auth import identify
from .db import engine
from .orders import status
router = APIRouter()

@router.get("/api/orders/{key}/events")
def events(key: str, authorization: str = Header("")):
    owner = identify(authorization)
    def read():
        with engine.begin() as db:
            return status(db, owner, key)["status"]

    async def stream():
        previous = None
        for _ in range(55):
            current = await run_in_threadpool(read)
            if current != previous:
                yield f"data: {json.dumps(current)}\n\n"
                previous = current
            if current in {"CANCELLED", "DELIVERED"}:
                break
            await asyncio.sleep(2)

    return StreamingResponse(stream(), media_type="text/event-stream")
