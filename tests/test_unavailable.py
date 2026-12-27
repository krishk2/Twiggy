import json

import pytest

from app.dataset import read_seed
from app.scoring import score


@pytest.mark.parametrize(("key", "expected"), [
    (5, "INR 40"), (6, "restaurant"), (15, "other chicken"),
    (20, "street-food"), (29, "other chicken"), (34, "INR 149"),
])
def test_unavailable(api, key, expected):
    case = next(row for row in read_seed()[2] if row["id"] == key)
    token = api.post("/api/eval/token", json=case["profile"]).json()["token"]
    api.headers["Authorization"] = "Bearer " + token
    stream = api.post("/api/chat", json={"message": case["text"]})
    answer = json.loads(stream.text.splitlines()[-1])
    assert answer["matches"] == [] and expected in answer["reply"]
    assert score(case, answer) == (False, False)
    options = answer.get("alternatives", [])
    assert bool(options) == (key in {15, 20, 29})
    if options:
        assert answer["quantity"] == (1 if key == 20 else 2)
        cap = 149 if key == 20 else 250
        assert all(hit["dish"]["price"] <= cap for hit in options)
    assert not api.post("/api/tools/view_cart", json={}).json()["lines"]
    assert not api.get("/api/orders").json()
