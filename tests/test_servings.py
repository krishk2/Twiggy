import pytest

from app.choices import choose


@pytest.mark.anyio
async def test_servings():
    async def search(name, **kwargs):
        assert name == "search_restaurants"
        assert kwargs["max_price"] == 250
        return {"result": []}

    await choose("chicken biryani for two", {"limit": 500}, False, {}, search)
