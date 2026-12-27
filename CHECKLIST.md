# Twiggy delivery checklist

Checked items have local evidence. Unchecked items list the remaining work.

- [x] Seed the original 120 restaurants and 3,000 dishes without seller descriptions.
- [x] Create isolated evaluator users via `POST /api/eval/token`.
- [x] Run all eight typed tools through the authenticated HTTP MCP endpoint.
- [x] Verify menu → cart → preview → order → history after reload in Chromium.
- [x] Exercise Supabase sign-in and sign-out with simulated Auth responses.
- [x] Exercise personal MCP credential issuance, revocation and rejection after revocation.

| Objective | Status | Remaining verification or implementation |
|---|---|---|
| M1 Accounts | Partial | Sign-up, login, password reset and profile editing implemented. Verify email and database flows on live Supabase. |
| M2 Commerce | Partial | Seeded search, menus, carts and lifecycle work. Replace city-center travel estimates with address coordinates. |
| M3 MCP | Local pass | Python SDK client tests pass. Demonstrate Inspector against a public HTTPS endpoint. |
| M4 Genie | Partial | Guided chat, suggestions, quantity edits, clarification and checkout buttons. Finish conversational swaps and reliable multi-turn constraints. |
| M5 Safety | Partial | Profile restrictions, expiry, replay and high-value checks implemented. Complete adversarial and per-request checks. |
| M6 Evals | Pending | Run 25 or more of the 40 intents and publish measured success, violations, calls, cost and latency. |
| G1 Streaming and trace | Partial | Last action shown. Stream replies and retain the full trace. |
| G2 Memory | Pending | Turn prior purchases into revalidated suggestions. |
| G3 Tracking | Partial | Orders refresh every five seconds. Push updates into chat. |
| Bonus | Pending | Expand Hinglish beyond quantity edits. Voice, group orders and contextual recommendations remain open. |
| Submission | Partial | Verify public repo visibility and unlock timing, deploy, document architecture and rehearse a real evaluation failure. |

See [setup](docs/supabase.md) and [test instructions](docs/testing.md).
