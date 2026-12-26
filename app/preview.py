from typing_extensions import TypedDict

from .approval import preview
from .cart import quote
from .results import Cart
from .state import account
from .transport import mcp, owner


class Preview(TypedDict):
    cart: Cart
    confirmation_id: str
    expires_at: float
    requires_second_confirmation: bool


@mcp.tool()
def preview_order() -> Preview:
    """Show the cart and wait for user approval before placing."""
    with account(owner.get(), write=True) as (db, profile, state):
        return preview(state, quote(db, profile, state))
