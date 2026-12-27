# Twiggy

[Objective checklist](CHECKLIST.md) · [Supabase authentication](docs/supabase.md)

FastAPI hosts eight commerce tools at `/mcp`. The React demo calls them through
the Python MCP client. Orders, delivery times and addresses are simulated.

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
Use Python 3.12, uv and Node 22.19+ on Windows. Download the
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
