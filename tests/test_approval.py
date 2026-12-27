import pytest

from app.approval import approve, preview
from app.choices import milder


def test_expired():
    cart = {"lines": [{"quantity": 1}], "total": 20}
    state = {}
    key = preview(state, cart)["confirmation_id"]
    state["preview"]["expires_at"] = 0
    with pytest.raises(ValueError):
        approve(state, cart, key, None)


@pytest.mark.anyio
async def test_milder():
    dish = dict(id="A", name="Paneer", restaurant_id="R", spice_level=4, price=150, rating=4)

    async def call(name, **args):
        if name == "view_cart":
            return {"lines": [{"dish": dish, "quantity": 2}]}
        if name == "get_menu":
            return {"result": [dish, dict(dish, id="B", spice_level=2)]}
        assert args == dict(replace_id="A", dish_id="B", quantity=2)
        return {"total": 300}

    assert (await milder("paneer", call))["cart"]["total"] == 300
