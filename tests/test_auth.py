from uuid import uuid4

import httpx
import pytest
from fastapi import HTTPException

from app.access import access
from app.auth import identify
from app.config import settings


def test_customer(monkeypatch):
    uid = str(uuid4())
    monkeypatch.setattr(settings, "supabase_url", "https://project.example")
    monkeypatch.setattr(httpx, "get", lambda *a, **kw: httpx.Response(200, json={"id": uid}))
    login = "Bearer example-session"
    assert identify(login) == "web:" + uid
    token = "Bearer " + access(False, login)["token"]
    assert identify(token) == "web:" + uid
    with pytest.raises(HTTPException):
        access(False, token)
    access(True, login)
    with pytest.raises(HTTPException):
        identify(token)
    monkeypatch.setattr(httpx, "get", lambda *a, **kw: httpx.Response(401))
    with pytest.raises(HTTPException):
        identify(login)
