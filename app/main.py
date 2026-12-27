from contextlib import asynccontextmanager

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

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
        if not (dist / "index.html").is_file() or not (dist / "assets").is_dir():
            raise RuntimeError("Missing storefront build")
        check_database()
    async with resources(), mcp.session_manager.run():
        yield


app = FastAPI(title="Twiggy", lifespan=lifespan)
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


dist = Path("web/dist")
if (dist / "assets").is_dir() and (dist / "index.html").is_file():
    app.mount("/assets", StaticFiles(directory=dist / "assets"))

    @app.get("/")
    def storefront():
        return FileResponse(dist / "index.html")


app.mount("/", AuthenticatedMCP(transport))
