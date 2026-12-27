import re


async def edit(text, call):
    count = re.fullmatch(r"make it (two|three|\d+)|do kar do|remove it|hata do", text)
    preview = text in {"yes", "confirm", "checkout", "preview", "order", "haan"}
    if not count and not preview:
        return
    cart = await call("view_cart")
    lines = cart["lines"]
    if preview and lines:
        return {"preview": await call("preview_order"),
                "reply": "Review the cart and confirm with the button to place your order."}
    if len(lines) != 1:
        return {"reply": "Which dish? Add one below or use the quantity controls."}
    quantity = {"two": 2, "three": 3, "do kar do": 2}.get(count[1] or text)
    if quantity is None:
        quantity = int(count[1] or 0)
    cart = await call("add_to_cart", dish_id=lines[0]["dish"]["id"],
                      quantity=quantity, set_quantity=True)
    return {"cart": cart, "reply": f"Updated your cart. Total INR {cart['total']}."}
