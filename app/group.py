import secrets
import time

from fastapi import APIRouter, Header, HTTPException

from .auth import identify
from .eval import digest
from .state import account

router = APIRouter()


@router.post("/api/group")
def invite(revoke: bool = False, authorization: str = Header("")):
    user = identify(authorization)
    if not user.startswith("web:") or authorization.split()[-1].startswith("tw_"):
        raise HTTPException(403, "Sign in first")
    with account(user, write=True) as (_, _, state):
        if revoke:
            state.pop("invite", None)
            return {"code": ""}
        items = state.get("items")
        if not items:
            raise HTTPException(400, "Add your first dish to choose a restaurant.")
        key = secrets.token_urlsafe(32)
        state["invite"] = {"hash": digest(key), "expires": time.time() + 900,
                           "first": next(iter(items))}
        return {"code": user.split(":")[1] + "." + key}
