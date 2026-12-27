import pytest
from sqlalchemy import event

from app.cart import quote
from app.db import engine
from app.profile import Profile


def test_batch():
    profile = Profile(city="Bengaluru", diet="nonveg", allergens=[], budget=5000)
    with engine.connect() as db:
        statements = []
        event.listen(db, "before_cursor_execute", lambda *args: statements.append(args[2]))
        items = {"D0001": 1, "D0003": 2}
        cart = quote(db, profile, {"items": items})
        assert len(statements) == 1
        assert [line["dish"]["id"] for line in cart["lines"]] == list(items)
        items["missing"] = 1
        with pytest.raises(ValueError, match="Unknown catalogue"):
            quote(db, profile, {"items": items})
