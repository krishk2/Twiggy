import secrets
import time

from fastapi import Body, Header, HTTPException

from .sharing import add
from .catalogue import lookup, menu
from .db import dishes
from .eval import digest
from .group import router
from .preferences import constrained
from .state import account


@router.post("/api/guest")
def guest(code: str = Header(), dish: str = Body("", embed=True)):
    uid, _, key = code.partition(".")
    try:
        with account("web:" + uid, write=bool(dish)) as (db, profile, state):
            link = state["invite"]
            if link["expires"] <= time.time() or not secrets.compare_digest(digest(key), link["hash"]):
                raise ValueError
            seller = lookup(db, dishes, link["first"])["restaurant_id"]
            choices = menu(db, constrained(profile, state.get("limits", {})), seller)
            if dish:
                add(db, profile, state, dish, choices)
            return choices
    except (ValueError, KeyError):
        raise HTTPException(400, "Link expired or dish unavailable for this cart.")
