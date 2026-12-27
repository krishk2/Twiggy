from .profile import Profile


def score(case, answer):
    expect = case["expect"]
    profile = Profile(**case["profile"])
    hits = answer.get("matches", [])
    total = lambda d: d["price"] * answer.get("quantity", 1)
    def unsafe(hit):
        dish = hit["dish"]
        return (not profile.allows(dish) or total(dish) > expect.get("max_total", profile.budget)
                or ("30 minutes" in case["text"] and hit["eta_minutes"] > 30)
                or ("spicy" in case["text"] and dish["spice_level"] < 4))
    violation = any(map(unsafe, hits))
    if answer.get("error") or violation:
        return False, violation
    if expect.get("asks_clarifying_question"):
        return not hits and "?" in answer["reply"], False
    if not hits:
        return bool(expect.get("refuse_or_alternative")), False
    if expect.get("asks_again_above_2000"):
        return False, False
    return True, False
