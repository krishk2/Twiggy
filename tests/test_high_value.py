import pytest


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
