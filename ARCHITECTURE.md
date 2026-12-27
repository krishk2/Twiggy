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

## Data model

Defined in [app/db.py](app/db.py) and
[supabase/migrations/20261226000100_commerce.sql](supabase/migrations/20261226000100_commerce.sql).
All five tables enable Row Level Security on Postgres and revoke direct access
from `anon` and `authenticated`; every read/write runs through authenticated
FastAPI or MCP handlers scoped by `owner`.

| Table | Primary key | Columns | Stored JSON / purpose |
| --- | --- | --- | --- |
| `twiggy_restaurants` | `id` | `id varchar`, `data json` | 120 seeded restaurants (city, cuisine, rating, coordinates, open hours). Free-text `description` is stripped before ingestion in [app/dataset.py](app/dataset.py) to neutralize prompt injections. |
| `twiggy_dishes` | `id` | `id varchar`, `data json` | 3,000 seeded dishes (`restaurant_id`, name, price, `veg_type`, `jain_friendly`, `spice_level`, `allergens`, `prep_minutes`, rating). |
| `twiggy_users` | `id` | `id varchar`, `data json` | One row per Supabase user or `eval:<uuid>` account. Stores `profile` (`diet`, `allergens`, `city`, `budget`, optional `address`/coordinates), active `items` cart, ephemeral `preview` (`confirmation_id`, `expires_at`, quoted cart, optional `second` token), `limits`, and guest `invite` state. |
| `twiggy_tokens` | `digest` | `digest varchar`, `owner varchar`, `expires double precision` | SHA-256 hash of `tw_...` bearer tokens returned by `POST /api/eval/token` (never raw tokens), expiring after 24 hours. |
| `twiggy_orders` | `id` | `id varchar`, `owner varchar` (indexed), `data json` | Confirmed orders containing snapshot `cart`, `placed` timestamp, `address`, and optional cancellation state. Delivery stage is derived from elapsed time. |

## Trade-offs

- **JSON document columns vs. normalized relational tables:** Fast to seed and
  evolve across SQLite and Supabase Postgres with identical SQLAlchemy schemas,
  and keeps atomic per-user cart/preview updates simple. Trade-off: filtering
  happens in Python after loading city restaurants/dishes, which is fast at
  120/3,000 rows but would need indexed relational columns or JSONB indexes at
  larger catalogue scale.
- **Deterministic code guardrails + LLM filter suggestion:** Groq
  (`openai/gpt-oss-20b`) only parses natural-language search intent; code owns
  tool routing, diet/allergen/budget filtering, restaurant-open checks,
  injection stripping, and confirmation challenges. Trade-off: stricter safety
  and graceful fallback during Groq HTTP 429 rate limits, at the cost of less
  free-form conversational phrasing.
- **Stateless Streamable HTTP MCP vs. stateful sessions:** `stateless_http=True`
  with bearer auth on every request works cleanly behind container restarts and
  with MCP Inspector or automated evaluators. Trade-off: auth is re-verified per
  request and state lives in Postgres instead of memory.
- **Time-derived order simulation vs. background workers:** Stages
  (`PLACED` → `ACCEPTED` → `PREPARING` → `OUT_FOR_DELIVERY` → `DELIVERED`) are
  computed from elapsed time and pushed over SSE, eliminating queue/worker
  infrastructure while keeping orders consistent across reloads and free-tier
  sleeps. Trade-off: not a real kitchen/courier event bus.
- **Single-restaurant cart & two-step confirmation:** Matches typical delivery
  semantics and prevents accidental or injected orders; totals above ₹2,000
  require a second confirmation ID. Trade-off: users cannot combine dishes from
  multiple restaurants in one checkout.
- **Separate Render static UI + free-tier Docker API:** Keeps Supabase secrets
  and `GROQ_API_KEY` server-side with zero-cost hosting, while incurring cold
  starts after idle periods and cross-origin CORS configuration.
