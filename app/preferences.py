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


def check_delivery(db, profile, limits, lines):
    if not lines:
        return
    from .search import search

    if limits.get("max_eta"):
        travel = {r["id"]: t for r, t in search(db, profile, "", 0)}
        for line in lines:
            dish = line["dish"]
            if dish["prep_minutes"] + travel[dish["restaurant_id"]] > limits["max_eta"]:
                raise ValueError("Delivery too late")
