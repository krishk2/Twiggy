# Twiggy

[Objective checklist](CHECKLIST.md) · [Supabase authentication](docs/supabase.md)

FastAPI hosts eight commerce tools at `/mcp`. The React demo calls them through
the Python MCP client. Orders, delivery times and addresses are simulated.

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
