from math import asin, ceil, cos, radians, sin, sqrt
from statistics import mean

from sqlalchemy import select

from .db import restaurants


def travel(place, city, profile):
    a, b = radians(place["lat"]), radians(place["lng"])
    if profile.latitude is not None:
        c, d = radians(profile.latitude), radians(profile.longitude)
    else:
        c, d = (radians(mean(row[key] for row in city)) for key in ("lat", "lng"))
    h = sin((a-c)/2)**2 + cos(a)*cos(c)*sin((b-d)/2)**2
    return ceil(2 * 6371 * asin(sqrt(h)) * 60 / 20)


def city_places(db, profile):
    query = select(restaurants.c.data).where(
        restaurants.c.data["city"].as_string() == profile.city)
    return list(db.scalars(query))


def search(db, profile, cuisine, min_rating):
    city = city_places(db, profile)
    for r in city:
        if not r["is_open"] or r["rating"] < min_rating:
            continue
        if cuisine and cuisine.casefold() != r["cuisine"].casefold():
            continue
        yield r, travel(r, city, profile)
