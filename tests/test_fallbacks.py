import pytest

from app.choices import choose
from app.dataset import read_seed


def test_injected_descriptions_never_reach_search():
    places, _, _ = read_seed()
    assert all("description" not in row for row in places)


@pytest.mark.anyio
async def test_numbered_restaurant_requires_exact_name():
    async def search(name, **args):
        assert args["query"] == "spice house 7"
        return {"result": [{"name": "Spice House 70"}]}

    answer = await choose("order from spice house 7", {}, False, {}, search)
    assert not answer["matches"] and "restaurant" in answer["reply"]


@pytest.mark.anyio
async def test_exact_only():
    async def search(name, **args):
        assert args["query"] == "chicken biryani"
        return {"result": []}

    result = await choose("only chicken biryani", {}, False, {}, search)
    assert not result.get("alternatives")
