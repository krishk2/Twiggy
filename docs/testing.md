# Test the seeded local service

Run from the repo root with the API already listening on port 8000.

```powershell
$profile = '{"diet":"veg","allergens":["peanut"],"city":"Bengaluru","budget":500}'
$uri = 'http://127.0.0.1:8000/api/eval/token'
$auth = Invoke-RestMethod -Method Post -Uri $uri -ContentType application/json -Body $profile
.\.venv\Scripts\python.exe -m pytest -q
```

Use MCP Inspector with Streamable HTTP at `http://127.0.0.1:8000/mcp`.
Set the Authorization header to `Bearer ` followed by the value of `$auth.token`.
Every token request creates an isolated test account. The token expires in 24 hours.

1. Run `get_menu` with restaurant_id R001.
2. Run `add_to_cart` with dish_id D0001 and quantity 1. Check `view_cart`.
3. Run `preview_order` and ask the user to approve the displayed cart.
4. Submit the confirmation_id to `place_order` after approval. For totals above
   ₹2,000 obtain a second approval and include the returned second_confirmation_id.
5. Use the order_id for `track_order` or `cancel_order` within the first 25 seconds.

The API tests create real evaluator profiles and simulated orders in the
running service. Use a dedicated database. Mocked account tests instead use
a disposable SQLite database. To reproduce the final benchmark, run both API
and benchmark with DATABASE_URL set to the same seeded SQLite file. Configure
Groq in the benchmark process. A cloud run will target your configured database.

For browser tests start the Vite server on port 5173. Playwright intercepts
the public configuration to isolate demo checkout and the simulated login.
The checkout test still uses the running API and its database.
In `web/` run `npx.cmd playwright install chromium --only-shell` then
`npm.cmd test`. Use `npm.cmd run build` to check TypeScript and bundle the UI.
