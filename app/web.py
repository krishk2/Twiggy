from fastapi import APIRouter, Header, HTTPException
from starlette.concurrency import run_in_threadpool

from .auth import identify
from .client import connect
from .config import settings
from .limits import restrictions
from .query import filters

router = APIRouter()


@router.get("/api/config")
def config():
    return {"url": settings.supabase_url, "key": settings.supabase_publishable_key,
            "ai": bool(settings.groq_api_key)}


async def suggestions(message: str):
    text = message[:500].lower().strip()
    limits = restrictions(text)
    args = await filters(text, limits, True, {})
    if "limit" in limits:
        args["max_price"] = min(args.get("max_price", limits["limit"]), limits["limit"])
    for key in ("diet", "avoid"):
        if key in limits:
            args[key] = limits[key]
    return args


@router.post("/api/tools/{name}")
async def invoke(name: str, arguments: dict, authorization: str = Header("")):
    user = await run_in_threadpool(identify, authorization)
    if name == "suggest":
        if not user.startswith("web:") or not settings.groq_api_key:
            raise HTTPException(403, "Sign in to use Genie")
        arguments = await suggestions(arguments["message"])
        name = "search_restaurants"
    async with connect(authorization) as session:
        result = await session.call_tool(name, arguments)
    if result.isError:
        raise HTTPException(400, "That action is unavailable. Check your profile and cart.")
    return result.structuredContent
