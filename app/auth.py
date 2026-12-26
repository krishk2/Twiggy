import time

import jwt
from fastapi import HTTPException
from sqlalchemy import select

from .config import settings
from .db import engine, tokens
from .eval import digest

issuer = settings.supabase_url.rstrip("/") + "/auth/v1"
keys = jwt.PyJWKClient(issuer + "/.well-known/jwks.json") if settings.supabase_url else None

def identify(header: str) -> str:
    scheme, _, token = header.partition(" ")
    if scheme.lower() == "bearer" and token.startswith("tw_"):
        with engine.connect() as db:
            owner = db.scalar(select(tokens.c.owner).where(
                tokens.c.digest == digest(token), tokens.c.expires > time.time()))
            if owner:
                return owner
    elif scheme.lower() == "bearer" and token and keys:
        try:
            key = keys.get_signing_key_from_jwt(token).key
            claims = jwt.decode(token, key, algorithms=["ES256", "RS256"], issuer=issuer,
                                audience="authenticated", options={"require": ["exp", "sub"]})
            return "web:" + claims["sub"]
        except jwt.PyJWTError:
            pass
    raise HTTPException(401, "Invalid or expired bearer token")
