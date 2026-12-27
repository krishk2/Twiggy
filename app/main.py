from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import accounts, basket, checkout, discovery, eval, tracking  # noqa: F401
from . import access, history
from .gateway import AuthenticatedMCP
from .transport import mcp
from .web import router as web_router

transport = mcp.streamable_http_app()


@asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield


app = FastAPI(title="Twiggy", lifespan=lifespan)
app.include_router(eval.router)
app.include_router(accounts.router)
app.include_router(web_router)
app.include_router(access.router)
app.include_router(history.router)


@app.get("/healthz")
def health():
    return {"status": "ok"}


app.mount("/", AuthenticatedMCP(transport))
