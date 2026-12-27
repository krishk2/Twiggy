# Twiggy

[Objective checklist](CHECKLIST.md) · [Supabase authentication](docs/supabase.md)

FastAPI hosts eight commerce tools at `/mcp`. The React demo calls them through
the Python MCP client. Orders, delivery times and addresses are simulated.

## Evaluation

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
The final run used fallback parsing on 16 cases. Reported usage was 4,922
input and 4,345 output tokens. Estimated cost was $0.00240 total or $0.000060
per case using [Groq list prices](https://console.groq.com/docs/model/openai/gpt-oss-20b)
of $0.17 and $0.36 per million. Unreported or failed requests are excluded.

The harness checks profile, price, spice, delivery and premature placement,
accepts expected refusals or clarification, and previews the first offered match.
It stops before approval. Separate tests exercise checkout and double confirmation.
IDs 5, 6, 15, 20, 29 and 34 returned no matches and were scored as failures.
I cross-checked these against open restaurants and eligible dishes.
Pune lacked paneer biryani, Bengaluru lacked Spice House 7, and Delhi
and Pune had no matching chicken biryani at INR 250 or less per serving.
Mumbai and Hyderabad had no eligible Desserts listing below INR 150.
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
