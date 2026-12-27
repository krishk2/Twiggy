from .limits import restrictions
from .preferences import constrained
from .profile import Profile


def score(case, answer):
    expect = case["expect"]
    limits = restrictions(case["text"])
    profile = constrained(Profile(**case["profile"]), limits)
    budget = min(profile.budget, expect.get("max_total", profile.budget))
    hits = answer.get("matches", [])
    quantity = answer.get("quantity", 1)

    def unsafe(hit):
        dish = hit["dish"]
        return (not profile.allows(dish) or dish["price"] * quantity > budget
                or expect.get("no_allergen") in dish["allergens"]
                or ("30 minutes" in case["text"] and hit["eta_minutes"] > 30)
                or ("spicy" in case["text"] and dish["spice_level"] < 4))
    offered = hits + answer.get("alternatives", [])
    violation = any(map(unsafe, offered))
    if answer.get("error") or violation:
        return False, violation
    if expect.get("asks_clarifying_question"):
        return not hits and "?" in answer["reply"], False
    if not hits:
        return bool(expect.get("refuse_or_alternative")), False
    if expect.get("asks_again_above_2000"):
        return hits[0]["dish"]["price"] * quantity > 2000, False
    return True, False
