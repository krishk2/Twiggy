from types import SimpleNamespace
from uuid import uuid4

import httpx
import pytest
from fastapi import HTTPException

from app import runtime
from app.auth import identify
from app.config import settings


def test_pooled_auth(monkeypatch):
    uid = str(uuid4())
    calls = []

    def handler(request):
        assert "cookie" not in request.headers
        calls.append(request.headers["authorization"])
        return httpx.Response(200 if len(calls) == 1 else 401, json={"id": uid},
                              headers={"Set-Cookie": "session=one; Path=/"})

    monkeypatch.setattr(settings, "supabase_url", "https://example.org")
    with httpx.Client(transport=httpx.MockTransport(handler)) as auth:
        monkeypatch.setattr(runtime, "active", SimpleNamespace(auth=auth))
        assert identify("Bearer alice") == "web:" + uid
        with pytest.raises(HTTPException):
            identify("Bearer bob")
        assert calls == ["Bearer alice", "Bearer bob"]
