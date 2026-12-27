from contextlib import asynccontextmanager

import httpx
from .schemas import TwiggySession as ClientSession
from mcp.client.streamable_http import streamable_http_client

from .runtime import transport
from .config import settings


@asynccontextmanager
async def connect(authorization: str):
    headers = {"Authorization": authorization}
    async with (
        httpx.AsyncClient(headers=headers, transport=transport(), trust_env=False, timeout=20) as http,
        streamable_http_client(settings.mcp_url, http_client=http) as streams,
        ClientSession(*streams[:2]) as session,
    ):
        await session.initialize()
        yield session
