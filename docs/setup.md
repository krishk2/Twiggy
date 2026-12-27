# Configuration

Copy `.env.example` to `.env` at the repository root. Keep it private.
Use SQLite locally or set DATABASE_URL to a Supabase PostgreSQL connection
using `postgresql+psycopg://` and TLS. Seed only a development database.
The seed command replaces the two catalogue tables' contents on each run.
It enables RLS on the Twiggy tables with no browser policies. Use a trusted
backend owner connection. The Python service enforces user ownership.

For email sign-in set SUPABASE_URL and SUPABASE_PUBLISHABLE_KEY.
FastAPI validates sessions with Supabase Auth. Configure SMTP for external
verification emails. Never enter a secret or service role key in the publishable
key setting. Restart the API after changing settings. A customer's first
login opens profile setup. Later profile edits reset the cart. The browser sends a Supabase access token to the API.

Set GROQ_API_KEY only for opt-in search suggestions on signed-in accounts.
The model gets the search text and can only propose filters. Add dietary
restrictions during onboarding. Free text is not a reliable safety filter.

## Work remaining

This is a development scaffold. The production permissions
strategy, abuse limits, live order events, full conversational edits,
request-specific constraints, OAuth discovery, 40-case evaluation report
and deployment remain open. ETA uses a city center and 20 km/h.
The simulator uses one restaurant per cart and zero fees. Actual user consent
in an external assistant depends on that client's confirmation UI.
