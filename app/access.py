import secrets
import time

from fastapi import APIRouter, Header, HTTPException

from .auth import identify
from .db import engine, tokens
from .eval import digest

router = APIRouter()


@router.post("/api/access")
def access(revoke: bool = False, authorization: str = Header("")):
    owner = identify(authorization)
    if not owner.startswith("web:") or authorization.split()[-1].startswith("tw_"):
        raise HTTPException(403, "Sign in through Supabase")
    with engine.begin() as db:
        db.execute(tokens.delete().where(tokens.c.owner == owner))
        if revoke:
            return {"token": None}
        token = "tw_" + secrets.token_urlsafe(32)
        db.execute(tokens.insert().values(
            owner=owner, digest=digest(token), expires=time.time() + 86400
        ))
        return {"token": token}
