# Render staging candidate

Use [New Blueprint](https://dashboard.render.com/blueprints) and grant access to
`krishk2/Twiggy`. Select `deploy/render-staging` and the root `render.yaml`.
Review the twiggy-ui static site and the Frankfurt twiggy Docker web service. Stop before applying if you
only want to stage. Applying creates the public service and starts a deploy.
Automatic deploys from later Git commits are disabled.

## Backend environment

| Variable | Value |
| --- | --- |
| DATABASE_URL | Accio-Job session pooler URI on port 5432, encoded password and `sslmode=require` |
| SUPABASE_URL | Accio-Job project URL |
| SUPABASE_PUBLISHABLE_KEY | Browser-safe publishable key |
| GROQ_API_KEY | Server-side Groq API key |
| UI_ORIGIN | Exact HTTPS origin of the static site |

Never upload the full `.env`. Render supplies the public HTTPS origin.
Keep port 8000 and loopback MCP. Startup checks the existing tables and catalogue.
Set VITE_API_ORIGIN on the static site to the backend HTTPS origin. Use the
assigned Render URLs or your configured custom domains, without paths.
If Render assigns different hostnames than expected, update both values,
rebuild the static site and redeploy the backend.
Do not run the seed command or migrations on deploy.

## After an authorized launch

Check `/healthz` on the backend and `/` on the static site. Allow the exact static site origin in Supabase
Auth redirects before testing signup and recovery. Check `/mcp` without
credentials for HTTP 401, then follow [the Inspector checks](testing.md).
Check Groq quota before measuring latency. See [performance](performance.md).
Before sharing publicly, review evaluator rate limits and data retention.
For a failed update, use Render Events to roll back to a known good deploy.

## Email redirects

In Supabase Authentication, open [URL Configuration](https://supabase.com/dashboard/project/_/auth/url-configuration).
Add `https://twiggy-ui.onrender.com` to Redirect URLs. Keep any required local
origins as separate entries. If Twiggy is the project's primary app, set Site URL
to the same HTTPS origin. Check any custom confirmation and recovery templates
for hard-coded localhost links. See [Supabase redirect rules](https://supabase.com/docs/guides/auth/redirect-urls).

Use a new signup link to verify the browser returns to the deployed frontend.
Check that password recovery opens the reset form on the same origin. Keep
confirmation links and session fragments out of logs and screenshots.

## Walkthrough

Ask for chicken biryani for two with a 500 rupee budget in Mumbai.
The first run scored three violations across cities because a serving could
cost up to 500. Checkout rejected oversized totals but search still offered them.
Search now caps a serving at 250. Show `tests/test_servings.py` and the
result for intent 8. Then show an ambiguous edit and a high-value confirmation.
Confirm repo visibility and creation time against the organizer's unlock time.
