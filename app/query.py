import re

from .genie import interpret
from .limits import constraints_only, restrictions


async def filters(text, limits, ai, usage):
    result = {}
    if constraints_only(text, restrictions(text)):
        result["query"] = ""
    elif ai:
        try:
            result = (await interpret(text, usage)).model_dump()
        except Exception:
            usage["fallback"] = True
    dish = re.search(r"(?:chicken |paneer )?biryani|egg fried rice|prawn curry|"
                     r"spice house \d+|dosa|noodles|idli|paneer|chicken|rice|pizza", text)
    if dish:
        result["query"] = dish[0]
    elif "dessert" in text or "chinese" in text:
        result.update(query="", cuisine="Desserts" if "dessert" in text else "Chinese")
    elif re.search(r"\b(lunch|dinner|breakfast|food|khana|something)\b", text) and (
            "diet" in limits or "min_spice" in limits):
        result["query"] = ""
    elif len(limits) > 1 or re.search(r"under|lunch|dinner|breakfast|khana|food", text):
        result.setdefault("query", "")
    elif not result:
        result["query"] = text
    for key in ("min_spice", "max_eta"):
        if key in limits:
            result[key] = limits[key]
    return result
