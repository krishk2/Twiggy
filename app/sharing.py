from .cart import quote


def add(db, profile, state, dish, choices):
    if not any(row["id"] == dish for row in choices):
        raise ValueError
    items = state.setdefault("items", {})
    if items.get(dish, 0) >= 99:
        raise ValueError
    items[dish] = items.get(dish, 0) + 1
    quote(db, profile, state)
    state.pop("preview", None)
