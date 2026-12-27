import time
from uuid import UUID

import httpx
from fastapi import HTTPException
from sqlalchemy import select

from . import runtime
from .config import settings
from .db import engine, tokens
from .eval import digest


def identify(header: str) -> str:
    scheme, _, token = header.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(401, "Bearer token required")
    if token.startswith("tw_"):
        with engine.connect() as db:
            if db.dialect.name == "postgresql":
                # One fresh SELECT per request, with no BEGIN or ROLLBACK on the wire.
                db = db.execution_options(isolation_level="AUTOCOMMIT")
            owner = db.scalar(select(tokens.c.owner).where(
                tokens.c.digest == digest(token), tokens.c.expires > time.time()))
            if owner:
                return owner
    elif settings.supabase_url:
        headers = {"Authorization": header, "apikey": settings.supabase_publishable_key}
        try:
            url = settings.supabase_url.rstrip("/") + "/auth/v1/user"
            if runtime.active:
                response = runtime.active.auth.send(httpx.Request("GET", url, headers=headers))
            else:
                response = httpx.get(url, headers=headers, timeout=8)
            if response.is_success:
                return f"web:{UUID(response.json()['id'])}"
            if response.status_code >= 500:
                raise HTTPException(503, "Sign-in service unavailable")
        except (httpx.HTTPError, ValueError, KeyError) as exc:
            raise HTTPException(503, "Sign-in service unavailable") from exc
    raise HTTPException(401, "Invalid or expired bearer token")
