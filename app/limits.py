import re
from typing import get_args

from .profile import Allergen

PRICE = re.compile(r"(under|below|up to)\s*(?:₹|inr|rs\.?)?\s*(\d+)")
ETA = re.compile(r"(\d+)\s*min(?:ute)?s?\b")


def constraints_only(text, requested):
    """Skip free-text inference only when every term is accounted for."""
    if not requested:
        return False
    rest = PRICE.sub(" ", ETA.sub(" ", text.lower().replace("tree nuts", "tree_nut")))
    words = set(re.findall(r"\w+", rest))
    allowed = {
        "a", "an", "the", "i", "am", "order", "get", "me", "please", "show", "want",
        "something", "food", "meal", "lunch", "dinner", "breakfast", "that", "arrives",
        "in", "within", "with", "and",
    }
    if "diet" in requested:
        allowed.update(("veg", "vegetarian", "jain"))
    if "min_spice" in requested:
        allowed.update(("spicy", "teekha", "not", "less", "kam"))
    if "avoid" in requested:
        allowed.update(("without", "no", "allergic", "to", "avoid", "bina", "free"))
        for item in requested["avoid"]:
            allowed.update((item, item + "s"))
    return words <= allowed


def restrictions(text):
    text = text.lower().replace("tree nuts", "tree_nut")
    avoid = [a for a in get_args(Allergen) if re.search(
        rf"(?:without|no|allergic to|avoid|bina) {a}s?\b|{a}[- ]free", text)]
    price = PRICE.search(text)
    eta = ETA.search(text)
    result = {}
    if avoid:
        result["avoid"] = avoid
    if price:
        result["limit"] = int(price[2]) - int(price[1] != "up to")
    if eta:
        result["max_eta"] = int(eta[1])
    if "jain" in text:
        result["diet"] = "jain"
    elif re.search(r"(?<!non[ -])\bveg(?:etarian)?\b", text):
        result["diet"] = "veg"
    if "less spicy" in text or "not spicy" in text or "kam teekha" in text:
        result["min_spice"] = 0
    elif "spicy" in text or "teekha" in text:
        result["min_spice"] = 4
    return result
