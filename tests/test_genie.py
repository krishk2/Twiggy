def test_limits(api):
    profile = {"diet": "veg", "city": "Bengaluru", "allergens": [], "budget": 1000}
    token = api.post("/api/eval/token", json=profile).json()["token"]
    api.headers["Authorization"] = "Bearer " + token

    def chat(message):
        import json
        response = api.post("/api/chat", json={"message": message})
        return json.loads(response.text.splitlines()[-1])

    def tool(name, **args):
        return api.post("/api/tools/" + name, json=args)

    assert "?" in chat("make it two")["reply"]
    hits = chat("spicy under 300 in 30 minutes, no peanuts")["matches"]
    assert all("peanut" not in hit["dish"]["allergens"] for hit in hits)
    assert tool("add_to_cart", dish_id="D2114").is_success
    assert chat("make it two")["error"]
    preview = chat("yes")["preview"]
    assert not api.get("/api/orders").json()
    assert tool("place_order", confirmation_id=preview["confirmation_id"]).is_success
    assert chat("my usual")["usual"]["id"] == "D2114"
    assert chat("under 10")["matches"] == []
    assert "usual" not in chat("my usual")
    assert "cleared" in chat("reset filters")["reply"]
