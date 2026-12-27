import re

from .query import filters


async def choose(text, limits, ai, usage, call):
    swap = re.match(r"(?:swap|replace) (.+?) (?:with|for) (.+)", text)
    if swap and "less spicy" in swap[2]:
        return await milder(swap[1].removeprefix("the "), call)
    args = await filters(swap[2] if swap else text, limits, ai, usage)
    qty = re.search(r"\b(?:for|order|add) (\d+|two)\b", text)
    count = 2 if qty and qty[1] == "two" else int(qty[1]) if qty else 1
    if not 1 <= count <= 99:
        return {"reply": "How many servings between 1 and 99?"}
    if "limit" in limits:
        args["max_price"] = min(args.get("max_price", limits["limit"]), limits["limit"] // count)
    restaurant = re.match(r"order from ([^,]+\s\d+)(?:,|$)", text)
    if restaurant:
        args["query"] = restaurant[1]
    hits = (await call("search_restaurants", **args))["result"]
    if restaurant:
        hits = [hit for hit in hits if hit["name"].casefold() == restaurant[1].casefold()]
        if not hits:
            return {"matches": [], "reply": f"No eligible menu for {restaurant[1]}. "
                    "Which restaurant should I try instead?"}
    if not hits:
        if swap:
            return {"reply": "No eligible replacement. Your cart is unchanged."}
        response = unavailable(args, count)
        if not re.search(r"\b(only|exactly)\b|no substitutes", text):
            await suggest_alternatives(args, count, call, response)
        return response
    if swap:
        cart = await call("view_cart")
        lines = [l for l in cart["lines"] if swap[1].removeprefix("the ") in l["dish"]["name"].lower()]
        if len(lines) != 1:
            return {"reply": "Which single cart item should I replace?"}
        cart = await call("add_to_cart", dish_id=hits[0]["dish"]["id"],
                          replace_id=lines[0]["dish"]["id"], quantity=lines[0]["quantity"])
        return {"cart": cart, "reply": "Swapped for " + hits[0]["dish"]["name"] + "."}
    return {"matches": hits, "quantity": count, "reply": f"Choose a dish for {count} below."}


def unavailable(args, count):
    cap = args.get("max_price")
    item = args.get("cuisine") or args.get("query") or "dish"
    reason = f"No eligible match for {item}"
    if count > 1:
        reason += f" for {count} servings"
    if cap is not None:
        reason += f" at INR {cap} or less each"
    question = "Change the dish or serving count?" if count > 1 else "What else should I look for?"
    return {"matches": [], "reply": f"{reason}. {question}"}


async def suggest_alternatives(args, count, call, response):
    query = args.get("query", "")
    if query in {"chicken biryani", "paneer biryani"}:
        ingredient = query.split()[0]
        other = {**args, "query": ingredient}
        description = f"other {ingredient} dishes"
    elif args.get("cuisine") == "Desserts":
        other = {**args, "cuisine": "Street Food"}
        description = "street-food snacks"
    else:
        return
    hits = (await call("search_restaurants", **other))["result"]
    if other.get("query"):
        hits = [h for h in hits if other["query"] in h["dish"]["name"].lower()]
    if hits:
        response.update(alternatives=hits[:3], quantity=count,
                        reply=f"No eligible {query or 'dessert'} found. "
                        f"Would you like one of these {description} instead?")


async def milder(name, call):
    cart = await call("view_cart")
    matches = [l for l in cart["lines"] if name in l["dish"]["name"].lower()]
    if len(matches) != 1:
        return {"reply": "Which dish should I replace?"}
    old, qty = matches[0]["dish"], matches[0]["quantity"]
    menu = await call("get_menu", restaurant_id=old["restaurant_id"])
    options = [d for d in menu["result"] if d["spice_level"] < old["spice_level"]
               and d["price"] <= old["price"]]
    if not options:
        return {"reply": "No milder match at that price. Try another restaurant?"}
    new = max(options, key=lambda d: d["rating"])
    cart = await call("add_to_cart", dish_id=new["id"], replace_id=old["id"], quantity=qty)
    return {"cart": cart, "reply": f"Swapped for {new['name']}, spice level {new['spice_level']}."}
