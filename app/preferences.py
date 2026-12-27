from .profile import Profile


def constrained(profile, limits):
    diet = limits.get("diet")
    ranks = ["jain", "veg", "eggetarian", "nonveg"]
    if diet and ranks.index(diet) < ranks.index(profile.diet):
        profile = profile.model_copy(update={"diet": diet})
    return profile.model_copy(update={
        "allergens": sorted(set(profile.allergens + limits.get("avoid", []))),
        "budget": min(profile.budget, limits.get("limit", profile.budget)),
    })


def check_delivery(db, profile, limits, lines, place=None):
    if not lines or "max_eta" not in limits:
        return
    from .catalogue import lookup
    from .db import restaurants
    from .search import city_places, travel

    if place is None:
        place = lookup(db, restaurants, lines[0]["dish"]["restaurant_id"])
    city = city_places(db, profile) if profile.latitude is None else []
    minutes = travel(place, city, profile)
    if any(line["dish"]["prep_minutes"] + minutes > limits["max_eta"] for line in lines):
        raise ValueError("Delivery too late")
