from fastapi import APIRouter, Header, HTTPException
from sqlalchemy import select

from .auth import identify
from .db import engine, users
from .profile import Profile
from .state import account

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


@router.patch("/api/profile")
def update(profile: Profile, authorization: str = Header("")) -> Profile:
    owner = identify(authorization)
    if not owner.startswith("web:") or authorization.split()[-1].startswith("tw_"):
        raise HTTPException(403, "Sign in to change preferences")
    if not profile.address.strip():
        raise HTTPException(422, "Delivery address required")
    with account(owner, write=True) as (_, _, state):
        state.clear()
        state["profile"] = profile.model_dump()
    return profile
