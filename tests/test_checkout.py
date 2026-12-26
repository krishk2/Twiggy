import pytest


@pytest.mark.anyio
async def test_checkout(customer):
    async with customer() as alice, customer() as bob:
        async def call(client, name, **args):
            result = await client.call_tool(name, args)
            assert not result.isError, result.content
            return result.structuredContent

        await call(alice, "add_to_cart", dish_id="D0001")
        assert (await call(bob, "view_cart"))["total"] == 0
        assert (await alice.call_tool("place_order", {})).isError
        preview = await call(alice, "preview_order")
        args = {"confirmation_id": preview["confirmation_id"]}
        assert (await bob.call_tool("place_order", args)).isError
        order = await call(alice, "place_order", **args)
        assert (await alice.call_tool("place_order", args)).isError
        key = {"order_id": order["order_id"]}
        assert (await bob.call_tool("track_order", key)).isError
        assert (await bob.call_tool("cancel_order", key)).isError
        assert (await call(alice, "cancel_order", **key))["status"] == "CANCELLED"
