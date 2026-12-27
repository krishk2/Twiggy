import re
from typing import get_args

from .profile import Allergen


def restrictions(text):
    text = text.lower().replace("tree nuts", "tree_nut")
    avoid = [a for a in get_args(Allergen) if re.search(
        rf"(?:without|no|allergic to|avoid|bina) {a}s?\b|{a}[- ]free", text)]
    price = re.search(r"(under|below|up to)\s*₹?\s*(\d+)", text)
    eta = re.search(r"(\d+)\s*min", text)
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
