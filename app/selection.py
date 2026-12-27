from .client import connect


async def select_first(auth, answer):
    hits = answer.get("matches", [])
    if not hits:
        return True, 0
    dish = hits[0]["dish"]
    quantity = answer.get("quantity", 1)
    async with connect(auth) as client:
        cart = await client.call_tool("add_to_cart", {
            "dish_id": dish["id"], "quantity": quantity,
        })
        if cart.isError:
            return False, 1
        preview = await client.call_tool("preview_order", {})
        if preview.isError:
            return False, 2
        data = preview.structuredContent
        return (bool(data["confirmation_id"]) and data["cart"] == cart.structuredContent
                and data["cart"]["total"] == dish["price"] * quantity), 2
