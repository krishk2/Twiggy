# P0 and P1 performance audit

Both runs used the same 40 supplied rows with three concurrent workers on
Windows, a local FastAPI server and the hosted Accio-Job database. Revisions
were `81479a9` and `5feba04`. Service startup and waiting for a worker are excluded.
Groq served 34 requests before. All 34 fell back after the daily quota ran out.
This is an observed comparison and cannot isolate the code changes.

| Mean per intent in ms | Before | After |
|---|---:|---:|
| Evaluator HTTP client | 712 | 0.33 |
| Create evaluator | 1,883 | 1,419 |
| Initial authentication | 599 | 311 |
| Genie turn | 9,484 | 5,186 |
| Select and preview | 4,709 | 1,686 |
| Verify order history | 1,889 | 1,473 |
| End to end including teardown | 20,066 | 10,395 |

P95 was 29.25 s before and 16.22 s after (nearest rank). The same 34 rows
passed and none violated the measured constraints. Both made 73 commerce
calls. MCP initialization fell from 57 to 39 requests, network schema
discovery from 56 to 6, and MCP auth checks from 242 to 157. Each request
still checks credentials. Account state and cart quotes are never cached.

The new Render region setting was not deployed or measured. A connection
ping still averaged 155 ms. Repeat with fresh Groq quota and measure again
from the Frankfurt API host before attributing gains to placement.

## CPU and local control

The API and benchmark shared a process. Sampled CPU work dropped from
91.31 to 10.65 CPU seconds, while total host utilization rose from 59% to
94% across four logical processors. The event loop still had a 926 ms P95
delay after optimization. These numbers do not measure database server CPU.

A second control forced the same local parser on SQLite for both revisions.
The baseline had transport errors on IDs 14 and 15. Among the 38 paired
completions, mean latency fell from 13.83 to 0.77 seconds. Host CPU was near
100% during both runs. These results describe this machine under contention,
not an expected production speedup.

Measure again on a quiet machine with provider headroom. Compare first
response time independently of test-account setup, preview and history.
The evaluator uses opaque bearer tokens, not Supabase email sessions.
