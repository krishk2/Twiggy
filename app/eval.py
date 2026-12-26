import secrets
import time
from hashlib import sha256
from uuid import uuid4

from fastapi import APIRouter

from .db import engine, tokens, users
from .profile import Profile

router = APIRouter()


def digest(token: str) -> str:
    return sha256(token.encode()).hexdigest()


@router.post("/api/eval/token")
def register(profile: Profile):
    owner = f"eval:{uuid4()}"
    token = "tw_" + secrets.token_urlsafe(32)
    with engine.begin() as db:
        db.execute(users.insert().values(id=owner, data={"profile": profile.model_dump()}))
        db.execute(tokens.insert().values(
            owner=owner, digest=digest(token), expires=time.time() + 86400
        ))
    return {"token": token}
