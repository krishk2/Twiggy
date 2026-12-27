from uuid import uuid4

import httpx
import pytest
from fastapi import HTTPException

from app.accounts import onboard, read_profile, update
from app.config import settings
from app.profile import Profile
from app.state import account


def test_profile_changes(monkeypatch):
    uid = str(uuid4())
    monkeypatch.setattr(settings, "supabase_url", "https://project.example")
    monkeypatch.setattr(httpx, "get", lambda *a, **kw: httpx.Response(200, json={"id": uid}))
    auth = "Bearer mock-user"
    profile = Profile(city="Pune", address="Test", allergens=[], diet="veg")
    assert read_profile(auth) is None
    onboard(profile, auth)
    with pytest.raises(HTTPException):
        onboard(profile, auth)
    with account("web:" + uid, write=True) as (_, _, state):
        state.update(items={"D0559": 1}, preview={"confirmation_id": "old"})
    update(profile.model_copy(update={"budget": 350}), auth)
    assert read_profile(auth).budget == 350
    with account("web:" + uid) as (_, _, state):
        assert "items" not in state and "preview" not in state
