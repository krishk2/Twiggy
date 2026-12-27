# Deploy a seeded project

1. Build the Dockerfile or import `render.yaml` as a Render Blueprint.
   Use the seeded Supabase database. The image excludes secrets and the dataset.
   New services use Frankfurt, matching the Accio-Job pooler region
   (eu-central-1). Existing Render services cannot switch regions in place.
   See [Render regions](https://render.com/docs/blueprint-spec#regions) and
   [Supabase regions](https://supabase.com/docs/guides/platform/regions).
   Confirm the actual database round trip from the deployed service before
   attributing any latency reduction to placement.
2. Configure the four credentials from [setup](supabase.md) in the host dashboard,
   including GROQ_API_KEY. Set PUBLIC_ORIGIN to the exact HTTPS origin without
   a trailing slash. Keep MCP_URL on the container loopback port 8000.
3. Add the HTTPS origin to Supabase redirect URLs. Check `/healthz` and open
   the root page. Complete signup and recovery using a controlled inbox.
4. Follow [the Inspector procedure](testing.md) using the HTTPS origin.
   Test a second token for isolation. Verify the browser shows delivery updates.
5. Before wider access, add ingress throttling for account issuance and chat,
   configure monitoring and set retention for expired evaluator accounts.

## Walkthrough

Ask for chicken biryani for two with a 500 rupee budget in Mumbai.
The first run scored three violations across cities because a serving could
cost up to 500. Checkout rejected oversized totals but search still offered them.
Search now caps a serving at 250. Show `tests/test_servings.py` and the
result for intent 8. Then show an ambiguous edit and a high-value confirmation.
Confirm repo visibility and creation time against the organizer's unlock time.
