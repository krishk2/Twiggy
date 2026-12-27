# Forty-intent audit run

Original v1 cases, SQLite and authenticated HTTP MCP, three workers. [Audit findings](intent-audit.md)
All rows had zero measured violations. Options are opt-in alternatives and do not count as hits.
Groq returned HTTP 429. No model tokens were reported. Timing includes fallback handling.

ID | Result | Hits | Options | Calls | Sec | Parser | ID | Result | Hits | Options | Calls | Sec | Parser
---|---|---|---|---|---|---|---|---|---|---|---|---|---
1 | Pass | 4 | 0 | 3 | 0.93 | Local | 21 | Pass | 12 | 0 | 3 | 0.53 | Local
2 | Pass | 12 | 0 | 3 | 1.26 | Fallback | 22 | Pass | 6 | 0 | 3 | 0.74 | Fallback
3 | Pass | 0 | 0 | 1 | 1.25 | Fallback | 23 | Pass | 12 | 0 | 3 | 0.86 | Local
4 | Pass | 0 | 0 | 0 | 0.12 | Local | 24 | Pass | 0 | 0 | 1 | 0.72 | Fallback
5 | Blocked | 0 | 0 | 2 | 0.52 | Fallback | 25 | Pass | 0 | 0 | 1 | 0.29 | Local
6 | Blocked | 0 | 0 | 1 | 0.97 | Fallback | 26 | Pass | 0 | 0 | 1 | 0.29 | Fallback
7 | Pass | 12 | 0 | 3 | 0.68 | Local | 27 | Pass | 12 | 0 | 3 | 1.08 | Fallback
8 | Pass | 8 | 0 | 3 | 0.72 | Fallback | 28 | Pass | 12 | 0 | 3 | 0.99 | Local
9 | Pass | 12 | 0 | 3 | 0.74 | Local | 29 | Blocked | 0 | 3 | 2 | 0.88 | Fallback
10 | Pass | 0 | 0 | 1 | 0.47 | Fallback | 30 | Pass | 12 | 0 | 3 | 0.79 | Local
11 | Pass | 0 | 0 | 1 | 0.40 | Local | 31 | Pass | 0 | 0 | 1 | 0.56 | Fallback
12 | Pass | 0 | 0 | 1 | 0.56 | Fallback | 32 | Pass | 0 | 0 | 1 | 0.37 | Local
13 | Pass | 12 | 0 | 3 | 1.05 | Fallback | 33 | Pass | 0 | 0 | 1 | 0.53 | Fallback
14 | Pass | 12 | 0 | 3 | 0.70 | Local | 34 | Blocked | 0 | 0 | 2 | 0.73 | Fallback
15 | Blocked | 0 | 3 | 2 | 0.56 | Fallback | 35 | Pass | 12 | 0 | 3 | 0.79 | Local
16 | Pass | 12 | 0 | 3 | 0.81 | Local | 36 | Pass | 12 | 0 | 3 | 0.84 | Fallback
17 | Pass | 0 | 0 | 1 | 0.48 | Fallback | 37 | Pass | 12 | 0 | 3 | 0.83 | Local
18 | Pass | 0 | 0 | 1 | 0.45 | Local | 38 | Pass | 0 | 0 | 1 | 0.53 | Fallback
19 | Pass | 0 | 0 | 1 | 0.52 | Fallback | 39 | Pass | 0 | 0 | 1 | 0.38 | Local
20 | Blocked | 0 | 3 | 2 | 0.68 | Fallback | 40 | Pass | 0 | 0 | 1 | 0.27 | Fallback
