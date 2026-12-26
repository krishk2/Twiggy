from .cart import quote
from .catalogue import menu
from .results import Cart, Dish
from .state import account
from .transport import mcp, owner


@mcp.tool()
def get_menu(restaurant_id: str) -> list[Dish]:
    """List eligible dishes for this restaurant."""
    with account(owner.get()) as (db, profile, _):
        return menu(db, profile, restaurant_id)

@mcp.tool()
def view_cart() -> Cart:
    with account(owner.get()) as args:
        return quote(*args)

@mcp.tool()
def add_to_cart(dish_id: str, quantity: int = 1) -> Cart:
    """Add 1 to 99 servings. Zero removes the line."""
    with account(owner.get(), write=True) as (db, profile, state):
        items = state.setdefault("items", {})
        if quantity < 0 or items.get(dish_id, 0) + quantity > 99:
            raise ValueError("Invalid quantity")
        items[dish_id] = items.get(dish_id, 0) + quantity
        if quantity == 0:
            items.pop(dish_id)
        state.pop("preview", None)
        return quote(db, profile, state)
