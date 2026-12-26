from typing_extensions import NotRequired, TypedDict

from .orders import status
from .state import account
from .transport import mcp, owner


class Order(TypedDict):
    status: str
    order_id: NotRequired[str]
    total: NotRequired[int]
    second_confirmation_id: NotRequired[str]


@mcp.tool()
def track_order(order_id: str) -> Order:
    """Read the current simulated delivery stage."""
    with account(owner.get()) as (db, _, _):
        return status(db, owner.get(), order_id)


@mcp.tool()
def cancel_order(order_id: str) -> Order:
    """Cancel a placed or accepted order."""
    with account(owner.get(), write=True) as (db, _, _):
        return status(db, owner.get(), order_id, cancel=True)
