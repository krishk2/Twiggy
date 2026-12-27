import asyncio
import json
from fastapi import APIRouter, Body, Header
from starlette.responses import StreamingResponse
from .auth import identify
from .config import settings
from .turn import turn
router = APIRouter()

@router.post("/api/chat")
def chat(message: str = Body(embed=True, min_length=1, max_length=500),
         authorization: str = Header("")):
    user = identify(authorization)
    ai = bool(settings.groq_api_key and user.startswith("web:"))

    async def stream():
        queue = asyncio.Queue()
        task = asyncio.create_task(turn(user, message, authorization, ai, queue.put_nowait))
        try:
            while event := await queue.get():
                yield json.dumps(event) + "\n"
        finally:
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)

    return StreamingResponse(stream(), media_type="application/x-ndjson")
