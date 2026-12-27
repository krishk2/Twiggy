import secrets
import time


def preview(state, cart):
    if not cart["lines"]:
        raise ValueError("Empty cart")
    state["preview"] = {
        "confirmation_id": secrets.token_urlsafe(32),
        "expires_at": time.time() + 300,
        "cart": cart,
    }
    return {**state["preview"], "requires_second_confirmation": cart["total"] > 2000}


def approve(state, cart, confirmation_id, second_id):
    pending = state.get("preview", {})
    if (not confirmation_id or pending.get("confirmation_id") != confirmation_id
            or pending["expires_at"] <= time.time() or pending["cart"] != cart):
        raise ValueError("Missing, stale or expired preview")
    if cart["total"] > 2000:
        if "second" not in pending:
            pending["second"] = secrets.token_urlsafe(32)
            return {"status": "SECOND_CONFIRMATION_REQUIRED",
                    "second_confirmation_id": pending["second"]}
        if second_id != pending["second"]:
            raise ValueError("Confirm the high-value purchase again")
    state.pop("preview")
    state.pop("items")
    state.pop("invite", None)
    state.pop("limits", None)
