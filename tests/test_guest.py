import pytest
from fastapi import HTTPException

from app.accounts import onboard
from app.guest import guest
from app.group import invite
from app.profile import Profile
from app.state import account


def test_invite(monkeypatch):
    from uuid import uuid4
    uid = "web:" + str(uuid4())
    monkeypatch.setattr("app.group.identify", lambda _: uid)
    monkeypatch.setattr("app.accounts.identify", lambda _: uid)
    onboard(Profile(city="Bengaluru", address="Home", budget=900, diet="veg", allergens=[]))
    with account(uid, write=True) as (_, _, state):
        state.update(items={"D2114": 1}, preview={"old": True})
    code = invite(authorization="Bearer test")["code"]
    guest(code, "D2114")
    with account(uid) as (_, _, state):
        assert "preview" not in state and state["items"] == {"D2114": 2}
    with pytest.raises(HTTPException):
        guest(code, "D0002")
    invite(True, "Bearer test")
    with pytest.raises(HTTPException):
        guest(code, "D2114")
