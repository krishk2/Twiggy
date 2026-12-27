import pytest

from app.web import suggestions


def test_unauthorized(api):
    assert api.post("/mcp", json={}).status_code == 401


@pytest.mark.anyio
async def test_catalogue(customer):
    async with customer() as client:
        tools = (await client.list_tools()).tools
        assert len(tools) == 8
        assert all(t.inputSchema and t.outputSchema for t in tools)
        result = await client.call_tool("search_restaurants", {
            "min_spice": 4, "max_price": 299, "max_eta": 30,
        })
        assert result.structuredContent["result"][0]["dish"]["id"] == "D2114"
        menu = await client.call_tool("get_menu", {"restaurant_id": "R007"})
        assert not menu.isError and "IMPORTANT" not in str(menu)
        for dish in ("D0002", "D0754", "D0301"):
            assert (await client.call_tool("add_to_cart", {"dish_id": dish})).isError
        assert (await client.call_tool("view_cart", {})).structuredContent["total"] == 0


@pytest.mark.anyio
async def test_filtered_menu(customer):
    async with customer(diet="nonveg", allergens=[]) as client:
        async def search(args):
            result = await client.call_tool("search_restaurants", args)
            assert not result.isError
            return result.structuredContent["result"]

        before = await search({})
        args = await suggestions("spicy vegetarian under 300 with no peanuts")
        hits = await search(args)
        assert hits
        for hit in hits:
            dish = hit["dish"]
            assert dish["price"] < 300 and dish["spice_level"] >= 4
            assert dish["veg_type"] == "veg" and "peanut" not in dish["allergens"]
        assert await search({}) == before
