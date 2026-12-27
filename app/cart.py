from .catalogue import eligible, lookup
from .db import dishes
from .preferences import check_delivery, constrained


def quote(db, profile, state):
    limits = state.get("limits", {})
    profile = constrained(profile, limits)
    lines = []
    total = 0
    seller = None
    for key, quantity in state.get("items", {}).items():
        item = lookup(db, dishes, key)
        if not eligible(db, profile, item):
            raise ValueError("Dish conflicts with profile or availability")
        if seller and seller != item["restaurant_id"]:
            raise ValueError("Choose a single restaurant per cart")
        seller = item["restaurant_id"]
        total += item["price"] * quantity
        lines.append({"dish": item, "quantity": quantity})
    check_delivery(db, profile, limits, lines)
    if total > profile.budget:
        raise ValueError("Cart exceeds your budget")
    return {"lines": lines, "total": total, "restaurant_id": seller}
