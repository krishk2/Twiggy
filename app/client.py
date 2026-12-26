from contextlib import asynccontextmanager

import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

from .config import settings


@asynccontextmanager
async def connect(authorization: str):
    headers = {"Authorization": authorization}
    async with httpx.AsyncClient(headers=headers, trust_env=False) as http:
        async with streamable_http_client(settings.mcp_url, http_client=http) as streams:
            async with ClientSession(*streams[:2]) as session:
                await session.initialize()
                yield session
