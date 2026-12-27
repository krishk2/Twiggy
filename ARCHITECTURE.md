# Twiggy architecture

```mermaid
flowchart LR
  UI[React] -->|email session| Auth[Supabase Auth]
  UI -->|bearer and chat NDJSON| API[FastAPI]
  API -->|validate session| Auth
  API -->|search text only| Groq
  API -->|MCP SDK| MCP["/mcp"]
  Client[External assistant] -->|personal or evaluator token| MCP
  MCP -->|owner-scoped transactions| DB[(Supabase Postgres)]
  API -->|profile, limits, history| DB
  API -->|SSE status changes| UI
```

Genie asks for a dish when the request is vague or a cart edit is ambiguous.
The model suggests search parameters. Code chooses tools, checks explicit limits
and filters the catalogue. Seller descriptions are discarded before ingestion.
A guest invitation grants menu access and single-serving additions only.

Checkout takes a write lock on the customer's state. It rebuilds the quote,
checks it against a five-minute preview and consumes the approval on purchase.
Edits invalidate the preview. Totals over INR 2,000 require another challenge.
The UI requires a button click. External clients must collect human consent.
The simulator derives status from elapsed time. A cancellation persists.

SQLite is for local tests. The production API uses a trusted DB connection
and RLS blocks browser access. Never expose the database URL to the frontend.
