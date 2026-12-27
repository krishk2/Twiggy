from sqlalchemy import select

from .db import dishes, restaurants
from .preferences import check_delivery, constrained


def cart_rows(db, items):
    if not items:
        return {}
    seller = dishes.c.data["restaurant_id"].as_string()
    query = (select(dishes.c.data, restaurants.c.data)
             .join(restaurants, restaurants.c.id == seller)
             .where(dishes.c.id.in_(list(items))))
    return {dish["id"]: (dish, place) for dish, place in db.execute(query)}


def quote(db, profile, state):
    limits = state.get("limits", {})
    profile = constrained(profile, limits)
    lines = []
    total = 0
    seller = place = None
    items = state.get("items", {})
    rows = cart_rows(db, items)
    if rows.keys() != items.keys():
        raise ValueError("Unknown catalogue ID")
    for key, quantity in items.items():
        item, place = rows[key]
        if place["city"] != profile.city or not place["is_open"] or not profile.allows(item):
            raise ValueError("Dish conflicts with profile or availability")
        if seller and seller != item["restaurant_id"]:
            raise ValueError("Choose a single restaurant per cart")
        seller = item["restaurant_id"]
        total += item["price"] * quantity
        lines.append({"dish": item, "quantity": quantity})
    check_delivery(db, profile, limits, lines, place)
    if total > profile.budget:
        raise ValueError("Cart exceeds your budget")
    return {"lines": lines, "total": total, "restaurant_id": seller}
