from fastapi import APIRouter, Header, HTTPException
from starlette.concurrency import run_in_threadpool

from .auth import identify
from .client import connect
from .config import settings
from .genie import interpret

router = APIRouter()


@router.get("/api/config")
def config():
    return {"url": settings.supabase_url, "key": settings.supabase_publishable_key,
            "ai": bool(settings.groq_api_key)}

@router.post("/api/tools/{name}")
async def invoke(name: str, arguments: dict, authorization: str = Header("")):
    user = await run_in_threadpool(identify, authorization)
    if name == "suggest":
        if not user.startswith("web:") or not settings.groq_api_key:
            raise HTTPException(403, "Sign in to use Genie")
        arguments = (await interpret(arguments["message"][:500])).model_dump()
        name = "search_restaurants"
    async with connect(authorization) as session:
        result = await session.call_tool(name, arguments)
    if result.isError:
        raise HTTPException(400, "That action is unavailable. Check your profile and cart.")
    return result.structuredContent
