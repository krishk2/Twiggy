from typing_extensions import TypedDict


class Dish(TypedDict):
    id: str
    restaurant_id: str
    name: str
    price: int
    veg_type: str
    jain_friendly: bool
    spice_level: int
    allergens: list[str]
    prep_minutes: int
    rating: float

class Line(TypedDict):
    dish: Dish
    quantity: int


class Cart(TypedDict):
    lines: list[Line]
    total: int
    restaurant_id: str | None
