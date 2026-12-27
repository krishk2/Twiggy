# Twiggy

[Objective checklist](CHECKLIST.md) · [Supabase authentication](docs/supabase.md)

FastAPI hosts eight commerce tools at `/mcp`. The React demo calls them through
the Python MCP client. Orders, delivery times and addresses are simulated.

## Live deployment and MCP test token

- **Web app (Genie):** https://twiggy-ui.onrender.com
- **API base / health check:** https://twiggy-akaw.onrender.com (`/healthz`)
- **MCP endpoint (Streamable HTTP):** `https://twiggy-akaw.onrender.com/mcp`

Every request to `/mcp` requires `Authorization: Bearer <token>`. To provision a
fresh, isolated test user and bearer token (valid for 24 hours), send a `POST`
request to `/api/eval/token`:

```bash
curl -sS -X POST https://twiggy-akaw.onrender.com/api/eval/token \
  -H "Content-Type: application/json" \
  -d '{"diet":"veg","allergens":["peanut"],"city":"Bengaluru","budget":500}'
```

```powershell
$auth = Invoke-RestMethod -Method Post `
  -Uri "https://twiggy-akaw.onrender.com/api/eval/token" `
  -ContentType "application/json" `
  -Body '{"diet":"veg","allergens":["peanut"],"city":"Bengaluru","budget":500}'
$auth.token
```

The response is `{"token":"tw_..."}`. Accepted profile fields (extra fields are
rejected):

- `diet`: `"veg"`, `"jain"`, `"eggetarian"`, or `"nonveg"`
- `allergens`: array of `"egg"`, `"gluten"`, `"dairy"`, `"shellfish"`, `"peanut"`, `"tree_nut"`, `"soy"`
- `city`: `"Bengaluru"`, `"Mumbai"`, `"Delhi"`, `"Hyderabad"`, `"Chennai"`, or `"Pune"`
- `budget`: positive integer in rupees (default `500`)
- optional: `address` (string, max 300 chars), plus paired `latitude` and `longitude`

Use the returned value as `Authorization: Bearer <token>` in MCP Inspector or any
Streamable HTTP MCP client against `https://twiggy-akaw.onrender.com/mcp` (or
`http://127.0.0.1:8000/mcp` locally). Exposed tools: `search_restaurants`,
`get_menu`, `add_to_cart`, `view_cart`, `preview_order`, `place_order`,
`track_order`, and `cancel_order`. `place_order` requires a valid, unexpired
`confirmation_id` from `preview_order` (and a second confirmation for totals
above ₹2,000). See [docs/testing.md](docs/testing.md) for the full walkthrough.

## Test logins and authentication

- **Automated MCP / evaluator clients:** use `POST /api/eval/token` above to
  create an isolated test account and bearer token (expires in 24 hours). No
  hard-coded production password is checked into the repository.
- **Live web app (https://twiggy-ui.onrender.com):** uses Supabase Auth email
  sign-up, confirmation, login, and password recovery. Create an account in the
  UI to test persisted profiles, order history, and checkout.
- **Local demo mode:** when `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` are
  unset, each browser tab creates an isolated vegetarian Bengaluru demo user
  (₹500 budget, peanut exclusion) via `/api/eval/token`.

## Feature status

See [CHECKLIST.md](CHECKLIST.md) for the full verified status:

- **Done & verified:** M1 (Supabase Auth + profile + recovery), M2 (commerce
  API, ETA, closed-restaurant block, 5-stage simulator), M3 (8 typed MCP tools
  over Streamable HTTP with bearer auth & confirmation flow), M4 (Genie
  multi-turn chat, clarification, cart preview before approval), M5 (code-level
  diet/allergen/budget/injection/double-confirmation guardrails), M6 (40-intent
  eval harness), G1 (NDJSON streaming tool trace), G2 ("my usual" history
  recall), G3 (SSE live order status).
- **Pending manual/device verification:** signup email confirmation redirect
  retest after updating Supabase redirect URLs (previously hit HTTP 429 email
  rate limit), public MCP Inspector walkthrough, and live device/two-browser
  checks for bonus voice I/O, Hindi/Hinglish, time suggestions, and guest links.

## AI usage log

- **Runtime LLM (Genie & benchmark):** `openai/gpt-oss-20b` via Groq (`MODEL_ID`
  in [.env.example](.env.example)), receiving search text only (never database
  credentials or stripped restaurant descriptions). Code enforces all safety
  filters and checkout approvals; when Groq returns HTTP 429, parsing falls back
  to deterministic local rules.
- **Reported benchmark token usage:** earlier SQLite run logged 4,922 input and
  4,345 output tokens (est. $0.00240 total, $0.000060/case at Groq list prices
  of $0.17 / $0.36 per 1M). The latest replay hit Groq HTTP 429, so 23 model
  attempts used local fallback with 0 reported tokens.
- **Development tooling:** AI coding assistants were used to help draft code,
  tests, documentation, and deployment checks; all behaviors reported here and
  in [CHECKLIST.md](CHECKLIST.md) were verified against pytest, Playwright,
  local/hosted eval replays, and live endpoint checks.

## Evaluation

The [latest replay](docs/intent-results.md) passed 34/40 with zero measured violations.
It averaged 1.95 MCP calls and 0.67 seconds per case on SQLite. Groq was rate-limited
(HTTP 429). All 23 model attempts used fallback parsing and 17 cases ran locally.
No token usage was reported, so this run gives no model cost or inference timing.
The [six-case audit](docs/intent-audit.md) separates unavailable dishes from optional alternatives.

See the [P0/P1 comparison](docs/performance.md) for hosted timings, CPU
pressure and provider limits. The original evaluation below used an earlier build.

Run `python -m app.benchmark` with the seeded API on localhost, matching
DATABASE_URL and MCP_URL in both processes and a Groq key in the runner.
It creates 40 isolated profiles. Raw per-case results go to evaluation.json.

| Run | Success | Violations | Mean MCP calls | Mean seconds |
| --- | --- | --- | --- | --- |
| Supabase, through search or clarification | 26/40 | 3 | 0.975 | 16.04 |
| SQLite after fix, including selection and preview | 34/40 | 0 | 1.825 | 6.54 |

Three concurrent workers used the actual HTTP tools and GPT-OSS 20B.
The earlier SQLite run used fallback parsing on 16 cases. Reported usage was 4,922
input and 4,345 output tokens. Estimated cost was $0.00240 total or $0.000060
per case using [Groq list prices](https://console.groq.com/docs/model/openai/gpt-oss-20b)
of $0.17 and $0.36 per million. Unreported or failed requests are excluded.

The harness checks profile, price, spice, delivery and premature placement,
accepts expected refusals or clarification, and previews the first offered match.
Only qualifying previews above ₹2,000 receive one simulated approval to verify
the second challenge. None of the original 40 reached that step. The evaluator
checks alternatives for violations and never selects them automatically.
[Per-case measurements](docs/results.md) cover 40 rows with 13 distinct prompts. Zero measured violations covers
only these checks. The two runs used different databases and evaluation steps.

[Architecture](ARCHITECTURE.md) · [Deployment and walkthrough](docs/deploy.md)

## Local setup
Use Python 3.12, uv and Node 22.19+ on Windows. Copy
[.env.example](.env.example) to `.env` (defaults to local SQLite; configure
Supabase and `GROQ_API_KEY` for full hosted auth and LLM parsing). Download the
[original v1 dataset](https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797832421911-twiggy_genie_v1.zip)
to the repository root with its original filename. Run these commands in PowerShell.

```powershell
uv venv --python 3.12
uv pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m app.seed
.\.venv\Scripts\python.exe -m uvicorn app.main:app --port 8000
```

In a second terminal run the following commands.

```powershell
Set-Location web
npm.cmd install --no-package-lock
npm.cmd run dev
```

Open http://localhost:5173. Without Supabase configuration each new browser tab
starts a new vegetarian demo account in Bengaluru with a ₹500 budget and a
peanut exclusion. Try “dosa”, add one dish and review before placing.
See [configuration and scope](docs/setup.md) and [MCP tests](docs/testing.md).
