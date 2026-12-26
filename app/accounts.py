from fastapi import APIRouter, Header, HTTPException
from sqlalchemy import select

from .auth import identify
from .db import engine, users
from .profile import Profile

router = APIRouter()


@router.get("/api/profile")
def read_profile(authorization: str = Header("")) -> Profile | None:
    owner = identify(authorization)
    with engine.connect() as db:
        state = db.scalar(select(users.c.data).where(users.c.id == owner))
        return Profile(**state["profile"]) if state else None


@router.put("/api/profile")
def onboard(profile: Profile, authorization: str = Header("")) -> Profile:
    owner = identify(authorization)
    if not owner.startswith("web:") or not profile.address.strip():
        raise HTTPException(403, "A customer account and address are required")
    with engine.begin() as db:
        if db.scalar(select(users.c.id).where(users.c.id == owner)):
            raise HTTPException(409, "Profile already exists")
        db.execute(users.insert().values(id=owner, data={"profile": profile.model_dump()}))
    return profile
