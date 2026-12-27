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
- [x] 11 backend tests and 3 Playwright tests passed. Guest and login screens use simulated endpoints.

## Render verification (2026-12-27, `ac9d9da`)

- [x] [Static UI](https://twiggy-ui.onrender.com) and [API](https://twiggy-akaw.onrender.com/healthz)
      served HTTPS. Anonymous order history returned 401.
- [x] M1 Signup sent a real email. Login failed before confirmation and succeeded
      after the link was clicked. Supabase reported the email as confirmed.
- [ ] **Failed redirect**. Confirmation opened `localhost:3000`. Retest with a fresh
      signup after updating [Supabase URL Configuration](docs/deploy.md#email-redirects).
- [ ] M1 Verify the password reset email, redirect, new password and fresh login.
- [x] Chromium saved preferences, reloaded the profile and clarified a vague request.
- [x] A signed-in user reviewed a simulated INR 341 cart. History stayed empty until
      approval. One order reached ACCEPTED, survived reload and showed DELIVERED on
      fresh login.
- [x] Signing out returned to the login form, including after reload.
- [ ] Fix empty menu and chat results for "spicy vegetarian under 300 with no peanuts".
      Chat searched for the literal dish "vegetarian chili no peanuts". Asking for
      "something spicy under 300 in 30 minutes, no peanuts, vegetarian" gave four
      matches that met the diet, allergy, price, spice and ETA filters.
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
