from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import access, accounts, chat, events, guest, basket, checkout, discovery, eval, history, tracking  # noqa: F401
from .config import settings
from .readiness import check_database
from .runtime import resources
from .gateway import AuthenticatedMCP
from .transport import mcp
from .web import router as web_router

transport = mcp.streamable_http_app()


@asynccontextmanager
async def lifespan(app):
    if settings.render:
        check_database()
    async with resources(), mcp.session_manager.run():
        yield


app = FastAPI(title="Twiggy", lifespan=lifespan)
if settings.ui_origin:
    app.add_middleware(CORSMiddleware, allow_origins=[settings.ui_origin.rstrip("/")],
                       allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
                       allow_headers=["Authorization", "Content-Type", "code"])

app.include_router(guest.router)
app.include_router(chat.router)
app.include_router(events.router)
app.include_router(eval.router)
app.include_router(accounts.router)
app.include_router(web_router)
app.include_router(access.router)
app.include_router(history.router)


@app.get("/healthz")
def health():
    return {"status": "ok"}


app.mount("/", AuthenticatedMCP(transport))
