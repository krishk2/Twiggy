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

## Pending verification

- [ ] M1 Use a controlled inbox for live signup, email confirmation, login and recovery.
- [x] Checked the six failures against the catalogue. No eligible exact matches were found.
- [ ] Bonus voice input/output, Hindi and Hinglish, time suggestions and guest links
      need device and two-browser checks. Guest restrictions have backend tests.
- [x] Docker build and offline smoke tests passed for the storefront, assets, health and MCP rejection.
- [x] 11 backend tests and 3 Playwright tests passed. Guest and login screens use simulated endpoints.
- [ ] [Deploy](docs/deploy.md) with HTTPS.
- [ ] Demonstrate public MCP in Inspector and verify repository visibility and unlock time.

See [Supabase](docs/supabase.md) and [tests](docs/testing.md).
