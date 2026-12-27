from sqlalchemy import select

from .catalogue import eligible, lookup
from .db import dishes, orders
from .preferences import check_delivery, constrained
from .state import account


def usual(user):
    with account(user) as (db, profile, state):
        limits = state.get("limits", {})
        profile = constrained(profile, limits)
        recent = select(orders.c.data).where(orders.c.owner == user).order_by(
            orders.c.data["placed"].as_float().desc()).limit(10)
        for order in db.scalars(recent):
            if order.get("cancelled"):
                continue
            for line in order["cart"]["lines"]:
                try:
                    dish = lookup(db, dishes, line["dish"]["id"])
                    check_delivery(db, profile, limits, [{"dish": dish}])
                    if eligible(db, profile, dish) and dish["price"] <= profile.budget:
                        return dish
                except ValueError:
                    continue
