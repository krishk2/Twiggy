from contextlib import asynccontextmanager
from unittest.mock import AsyncMock
import pytest

from app.workflow import Workflow


@pytest.mark.anyio
async def test_session_lifetime(monkeypatch):
    events = []

    @asynccontextmanager
    async def connect(auth):
        events.append(("open", auth))
        try:
            yield AsyncMock()
        finally:
            events.append(("close", auth))

    monkeypatch.setattr("app.workflow.connect", connect)
    async with Workflow("unused"):
        pass
    assert not events
    async with Workflow("alice") as first, Workflow("bob") as second:
        await first.call_tool("view_cart", {})
        await first.call_tool("view_cart", {})
        await second.call_tool("view_cart", {})
    assert events == [("open", "alice"), ("open", "bob"),
                      ("close", "bob"), ("close", "alice")]
