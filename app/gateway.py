from fastapi import HTTPException
from starlette.concurrency import run_in_threadpool
from starlette.datastructures import Headers
from starlette.responses import JSONResponse

from .auth import identify
from .transport import owner


class AuthenticatedMCP:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        header = Headers(scope=scope).get("authorization", "")
        try:
            user = await run_in_threadpool(identify, header)
        except HTTPException:
            response = JSONResponse({"detail": "Bearer token required"}, 401,
                                    headers={"WWW-Authenticate": "Bearer"})
            return await response(scope, receive, send)
        marker = owner.set(user)
        try:
            await self.app(scope, receive, send)
        finally:
            owner.reset(marker)
