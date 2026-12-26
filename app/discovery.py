from typing_extensions import TypedDict

from .catalogue import menu
from .results import Dish
from .search import search
from .state import account
from .transport import mcp, owner


class Match(TypedDict):
    restaurant_id: str
    name: str
    dish: Dish
    eta_minutes: int


@mcp.tool()
def search_restaurants(query: str = "", cuisine: str = "", max_price: int = 100000,
                       max_eta: int = 240, min_spice: int = 0, min_rating: float = 0) -> list[Match]:
    """Find open restaurants and matching dishes in your city. Prices in rupees."""
    hits = []
    with account(owner.get()) as (db, profile, _):
        for r, travel in search(db, profile, cuisine, min_rating):
            for d in menu(db, profile, r["id"]):
                eta = d["prep_minutes"] + travel
                if (query.casefold() in (r["name"] + " " + d["name"]).casefold()
                        and d["price"] <= max_price and d["spice_level"] >= min_spice and eta <= max_eta):
                    hits.append(Match(restaurant_id=r["id"], name=r["name"], dish=d, eta_minutes=eta))
    return sorted(hits, key=lambda h: (-h["dish"]["rating"], h["eta_minutes"], h["dish"]["price"], h["dish"]["id"]))[:12]
