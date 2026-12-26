from sqlalchemy import select

from .db import dishes, restaurants


def lookup(db, table, key):
    row = db.scalar(select(table.c.data).where(table.c.id == key))
    if not row:
        raise ValueError("Unknown catalogue ID")
    return row


def eligible(db, profile, dish):
    place = lookup(db, restaurants, dish["restaurant_id"])
    return place["city"] == profile.city and place["is_open"] and profile.allows(dish)


def menu(db, profile, restaurant_id):
    place = lookup(db, restaurants, restaurant_id)
    if not place["is_open"] or place["city"] != profile.city:
        raise ValueError("Restaurant unavailable")
    query = select(dishes.c.data).where(
        dishes.c.data["restaurant_id"].as_string() == restaurant_id)
    return [row for row in db.scalars(query)
            if profile.allows(row) and row["price"] <= profile.budget]
