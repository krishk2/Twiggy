import re

from .query import filters


async def choose(text, limits, ai, usage, call):
    swap = re.match(r"(?:swap|replace) (.+?) (?:with|for) (.+)", text)
    args = await filters(swap[2] if swap else text, limits, ai, usage)
    qty = re.search(r"\b(?:for|order|add) (\d+|two)\b", text)
    count = 2 if qty and qty[1] == "two" else int(qty[1]) if qty else 1
    if not 1 <= count <= 99:
        return {"reply": "How many servings between 1 and 99?"}
    if "limit" in limits:
        args["max_price"] = min(args.get("max_price", limits["limit"]), limits["limit"] // count)
    hits = (await call("search_restaurants", **args))["result"]
    if not hits:
        return {"matches": [], "reply": "No eligible matches. Which alternative should I try?"}
    if swap:
        cart = await call("view_cart")
        lines = [l for l in cart["lines"] if swap[1] in l["dish"]["name"].lower()]
        if len(lines) != 1:
            return {"reply": "Which single cart item should I replace?"}
        cart = await call("add_to_cart", dish_id=hits[0]["dish"]["id"],
                          replace_id=lines[0]["dish"]["id"], quantity=lines[0]["quantity"])
        return {"cart": cart, "reply": "Swapped for " + hits[0]["dish"]["name"] + "."}
    return {"matches": hits, "quantity": count, "reply": f"Choose a dish for {count} below."}
