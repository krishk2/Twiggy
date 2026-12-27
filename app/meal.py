from .cart import quote
from .limits import restrictions
from .state import account


def remember(user, text):
    new = restrictions(text)
    reset = text == "reset filters"
    with account(user, write=bool(new or reset)) as (db, profile, state):
        limits = state.get("limits", {})
        if reset:
            state.pop("limits", None)
            state.pop("preview", None)
            return {}
        if new:
            avoid = set(limits.get("avoid", [])) | set(new.get("avoid", []))
            limits.update(new, avoid=sorted(avoid))
            state["limits"] = limits
            state.pop("preview", None)
            quote(db, profile, state)
        return {**limits, "limit": min(profile.budget, limits.get("limit", profile.budget))}
