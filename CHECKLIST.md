# Twiggy delivery checklist

## Verified

- [x] Supabase Postgres has 120 restaurants, 3,000 dishes and RLS on five tables.
- [x] Supabase Auth settings respond, invalid sessions fail and Groq completes requests.
- [x] M2 Commerce includes cart, menus, order simulation and optional ETA coordinates.
- [x] M3 All eight typed tools pass through the authenticated local HTTP MCP client.
- [x] M4 Genie supports clarification, edits, swaps and review before button approval.
- [x] M5 Backend tests cover exclusions, replay, expired previews and double approval.
- [x] M6 [All 40 evaluation rows](README.md#evaluation) ran. Six cases remain unsuccessful.
- [x] G1 Chat streams progress, arguments and the final response as NDJSON events.
- [x] G2 "My usual" checks recent non-cancelled purchases against the current profile.
- [x] G3 Playwright observed delivery updates pushed through SSE after checkout.
- [x] Chromium verified simulated email login and real database order history after reload.
- [x] [Architecture](ARCHITECTURE.md), Dockerfile, Render configuration and demo notes.
- [x] Checked the six failures against the catalogue. No eligible exact matches were found.
- [x] Docker build and offline smoke tests passed for the storefront, assets, health and MCP rejection.
- [x] 38 backend tests and 5 Playwright tests passed on an isolated local catalogue.
      Local login, recovery and guest tests use simulated endpoints.
- [x] [All 40 replay results](docs/intent-results.md) show 34 passes and zero measured
      constraint violations. Groq rate limiting led to 23 model fallbacks.
- [x] [Audited all six blocked requests](docs/intent-audit.md). IDs 15, 20 and 29 offer
      opt-in alternatives. IDs 5, 6 and 34 ask for clarification. No carts changed.
- [x] A separate INR 2,860 test verified the second challenge and the evaluator's
      rejection of that total under an INR 400 budget.

## Render verification (2026-12-27)

Initial checks used `ac9d9da`. The search and recovery retest used the same
static site with backend `6a35c0d` for the signed-in checks.

- [x] [Static UI](https://twiggy-ui.onrender.com) and [API](https://twiggy-akaw.onrender.com/healthz)
      served HTTPS. Anonymous order history returned 401.
- [x] M1 Signup sent a real email. Login failed before confirmation and succeeded
      after the link was clicked. Supabase reported the email as confirmed.
- [ ] Retest signup confirmation after the [redirect update](docs/deploy.md#email-redirects).
      The original link opened `localhost:3000`. The new request specified the Render UI
      but Supabase returned HTTP 429 (email rate limit) before sending a link.
- [x] M1 The reset email opened the deployed UI. The inbox owner set a private
      password and signed in from a fresh browser. The profile and earlier order persisted.
- [x] Chromium saved preferences, reloaded the profile and clarified a vague request.
- [x] A signed-in user reviewed a simulated INR 341 cart. History stayed empty until
      approval. One order reached ACCEPTED, survived reload and showed DELIVERED on
      fresh login.
- [x] After recovery, the signed-in browser reviewed and approved a simulated INR 272
      order. The cart cleared, ACCEPTED appeared, and the order survived reload and
      reached DELIVERED. Sign-out persisted after another reload.
- [x] "spicy vegetarian under 300 with no peanuts" returned the same 12 dishes
      in menu search and chat, up from zero. Each was vegetarian, peanut-free by
      catalogue, spice level 4 or higher and below INR 300. A 30-minute cap left four.
- [x] The public MCP search matched chat. Repeat approval returned 400, and
      cancellation and tracking agreed. The INR 2,002 double-approval retest passed.
- [x] An evaluator order rejected duplicate approval and streamed all five delivery
      stages through DELIVERED. The cart cleared and "my usual" recalled the dish.
- [x] A separate INR 2,002 evaluator order required two approvals. Browser requests
      verified cancellation, tracking and history across the two Render origins.
- [x] The public MCP SDK client listed eight tools and read the evaluator cart.

## Pending verification

- [ ] Bonus voice input/output, Hindi and Hinglish, time suggestions and guest links
      need device and two-browser checks. Guest restrictions have backend tests.
- [ ] Demonstrate public MCP in Inspector and verify repository visibility and unlock time.

See [Supabase](docs/supabase.md) and [tests](docs/testing.md).
