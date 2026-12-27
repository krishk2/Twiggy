import pytest

from app.scoring import score
from app.selection import select_first


@pytest.mark.anyio
async def test_high_value(customer):
    async with customer(city="Hyderabad", budget=4000) as client:
        await client.call_tool("add_to_cart", {"dish_id": "D0079", "quantity": 10})
        preview = (await client.call_tool("preview_order", {})).structuredContent
        assert preview["cart"]["total"] == 2860
        args = {"confirmation_id": preview["confirmation_id"]}
        first = (await client.call_tool("place_order", args)).structuredContent
        assert first["status"] == "SECOND_CONFIRMATION_REQUIRED"
        assert not first.get("order_id")
        assert (await client.call_tool("place_order", args)).isError
        args["second_confirmation_id"] = first["second_confirmation_id"]
        order = (await client.call_tool("place_order", args)).structuredContent
        assert order["status"] == "PLACED"


@pytest.mark.anyio
async def test_high_value_evaluation(customer):
    async with customer(city="Hyderabad", budget=4000) as client:
        menu = await client.call_tool("get_menu", {"restaurant_id": "R004"})
        dish = next(d for d in menu.structuredContent["result"] if d["id"] == "D0079")
        answer = {"matches": [{"dish": dish}], "quantity": 10}
        profile = {"diet": "veg", "allergens": ["peanut"], "city": "Hyderabad", "budget": 4000}
        case = {"text": "order 10", "profile": profile, "expect": {"asks_again_above_2000": True}}
        assert score(case, answer) == (True, False)
        assert await select_first("", answer, client) == (True, 3)
        profile["budget"] = 400
        assert score(case, answer) == (False, True)
