from .cart import quote
from .preferences import constrained
from .catalogue import menu
from .results import Cart, Dish
from .state import account
from .transport import mcp, owner


@mcp.tool()
def get_menu(restaurant_id: str) -> list[Dish]:
    """List eligible dishes for this restaurant."""
    with account(owner.get()) as (db, profile, state):
        return menu(db, constrained(profile, state.get("limits", {})), restaurant_id)

@mcp.tool()
def view_cart() -> Cart:
    with account(owner.get()) as args:
        return quote(*args)

@mcp.tool()
def add_to_cart(dish_id: str, quantity: int = 1, set_quantity: bool = False,
                replace_id: str | None = None) -> Cart:
    """Add 1 to 99 servings. Zero removes the line."""
    with account(owner.get(), write=True) as (db, profile, state):
        items = state.setdefault("items", {})
        if replace_id:
            if replace_id not in items or quantity <= 0:
                raise ValueError("Select an existing item to replace")
            items.pop(replace_id)
        if set_quantity:
            items.pop(dish_id, None)
        if quantity < 0 or items.get(dish_id, 0) + quantity > 99:
            raise ValueError("Invalid quantity")
        items[dish_id] = items.get(dish_id, 0) + quantity
        if quantity == 0:
            items.pop(dish_id)
        state.pop("preview", None)
        return quote(db, profile, state)
