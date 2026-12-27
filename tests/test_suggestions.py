import pytest

from app.limits import restrictions
from app.query import filters
from app.web import suggestions


@pytest.mark.anyio
@pytest.mark.parametrize("text", [
    "spicy vegetarian under 300 with no peanuts",
    "something spicy, no peanuts, vegetarian under INR 300",
    "spicy veg under ₹300, peanut-free",
])
async def test_only_constraints(text, monkeypatch):
    async def unexpected(*args):
        pytest.fail("A filter-only request should not need the model")

    monkeypatch.setattr("app.query.interpret", unexpected)
    chat = await filters(text, restrictions(text), True, {})
    assert chat == {"query": "", "min_spice": 4}
    assert await suggestions(text) == {
        **chat, "max_price": 299, "diet": "veg", "avoid": ["peanut"]}


@pytest.mark.anyio
async def test_named_dish():
    text = "spicy paneer biryani under 350 in 30 minutes"
    args = await filters(text, restrictions(text), False, {})
    assert args == {"query": "paneer biryani", "min_spice": 4, "max_eta": 30}
