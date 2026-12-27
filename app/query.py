import re

from .genie import interpret


async def filters(text, limits, ai, usage):
    result = {}
    if ai:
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
    elif limits or re.search(r"lunch|dinner|breakfast|khana|food", text):
        if result.get("query", "").lower() in ("jain", "vegetarian", "light", "spicy"):
            result["query"] = ""
    elif not result:
        result["query"] = text
    for key in ("min_spice", "max_eta"):
        if key in limits:
            result[key] = limits[key]
    return result
