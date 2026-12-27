from contextlib import nullcontext

from .workflow import Workflow


async def select_first(auth, answer, workflow=None):
    hits = answer.get("matches", [])
    if not hits:
        return True, 0
    dish = hits[0]["dish"]
    quantity = answer.get("quantity", 1)
    scope = nullcontext(workflow) if workflow else Workflow(auth)
    async with scope as client:
        cart = await client.call_tool("add_to_cart", {
            "dish_id": dish["id"], "quantity": quantity,
        })
        if cart.isError:
            return False, 1
        preview = await client.call_tool("preview_order", {})
        if preview.isError:
            return False, 2
        data = preview.structuredContent
        total = dish["price"] * quantity
        if (not data["confirmation_id"] or data["cart"] != cart.structuredContent
                or data["cart"]["total"] != total):
            return False, 2
        if total <= 2000:
            return not data["requires_second_confirmation"], 2
        if not data["requires_second_confirmation"]:
            return False, 2
        # Simulate only the first approval on a high-value evaluator cart.
        first = await client.call_tool("place_order", {"confirmation_id": data["confirmation_id"]})
        challenge = first.structuredContent or {}
        return (not first.isError and challenge.get("status") == "SECOND_CONFIRMATION_REQUIRED"
                and bool(challenge.get("second_confirmation_id")) and not challenge.get("order_id")), 3
