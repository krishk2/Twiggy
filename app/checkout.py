import time
from uuid import uuid4

from .approval import approve
from .cart import quote
from .db import orders
from .preview import preview_order  # noqa: F401
from .state import account
from .tracking import Order
from .transport import mcp, owner


@mcp.tool()
def place_order(confirmation_id: str, second_confirmation_id: str | None = None) -> Order:
    """Place after approval. Ask again if a second confirmation is required."""
    with account(owner.get(), write=True) as (db, profile, state):
        cart = quote(db, profile, state)
        if challenge := approve(state, cart, confirmation_id, second_confirmation_id):
            return challenge
        key = str(uuid4())
        db.execute(orders.insert().values(id=key, owner=owner.get(),
                   data={"cart": cart, "placed": time.time(), "address": profile.address}))
        return Order(order_id=key, status="PLACED", total=cart["total"])
