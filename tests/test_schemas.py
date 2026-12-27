from unittest.mock import AsyncMock

import pytest
from mcp import ClientSession, types

from app import schemas


@pytest.mark.anyio
async def test_schema_cache(monkeypatch):
    monkeypatch.setattr(schemas, "_cached", None)
    monkeypatch.setattr(schemas.settings, "mcp_url", "http://127.0.0.1:8000/mcp")
    response = types.ListToolsResult(tools=[])
    send = AsyncMock(return_value=response)
    monkeypatch.setattr(ClientSession, "send_request", send)
    request = types.ClientRequest(types.ListToolsRequest())
    session = schemas.TwiggySession(AsyncMock(), AsyncMock())
    await session.send_request(request, types.ListToolsResult)
    cached = await session.send_request(request, types.ListToolsResult)
    assert cached is not response and cached == response
    assert send.await_count == 1
    monkeypatch.setattr(schemas, "monotonic", lambda: float("inf"))
    await session.send_request(request, types.ListToolsResult)
    assert send.await_count == 2
    monkeypatch.setattr(schemas.settings, "mcp_url", "https://example.org/mcp")
    await session.send_request(request, types.ListToolsResult)
    assert send.await_count == 3
