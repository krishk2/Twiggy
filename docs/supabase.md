# Supabase setup

Use a dedicated development project. Apply the SQL in `supabase/migrations`
through the Supabase SQL editor. It enables RLS and revokes browser database access.
FastAPI uses the owner connection to enforce permissions inside the application.

1. Set `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` in the root `.env`.
   Only a publishable or legacy anon key may be used here.
2. Set `DATABASE_URL` to the dashboard session pooler URI with an encoded
   password and `?sslmode=require`. Keep database credentials server-side.
3. Enable email/password sign-in. Allow the exact Vite origin as a redirect
   URL for confirmations and password reset. Configure SMTP for external users.
4. Run `python -m app.seed` with the environment activated. It replaces the
   dataset tables while preserving users and orders. Restart FastAPI.
5. Create an account, verify email, sign in, set the profile, then use
   Profile → Connect an assistant. The generated token works for 24 hours.
   Replacing or revoking it invalidates previous assistant access.

For local Supabase run `npx supabase start` with Docker running. Use the
local API URL, public key and database URI from the CLI in the same settings.
Open its local email inbox to follow verification and recovery links.
Never commit CLI credentials or paste them into screenshots.

FastAPI validates web access tokens via the project's Auth user endpoint.
Evaluator tokens create isolated test accounts and need no email.
Run automated browser tests in demo mode with empty Supabase settings.
