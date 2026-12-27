# SQLite replay

Pairs of independent rows. Usage shows prompt / completion tokens, fallback parsing or local routing.
All 40 rows recorded zero constraint violations. See [scoring notes](../README.md#evaluation).

ID | Result | Hits | Calls | Sec | Usage | ID | Result | Hits | Calls | Sec | Usage
---|---|---|---|---|---|---|---|---|---|---|---
1 | Pass | 4 | 3 | 14.67 | 285 / 365 | 21 | Pass | 12 | 3 | 5.63 | Fallback
2 | Pass | 12 | 3 | 10.45 | 273 / 139 | 22 | Pass | 6 | 3 | 4.79 | Fallback
3 | Pass | 0 | 1 | 6.07 | 271 / 154 | 23 | Pass | 12 | 3 | 5.7 | Fallback
4 | Pass | 0 | 0 | 2.28 | Local | 24 | Pass | 0 | 1 | 5.99 | Fallback
5 | Fail | 0 | 1 | 8.19 | 277 / 153 | 25 | Pass | 0 | 1 | 3.66 | Local
6 | Fail | 0 | 1 | 9.07 | 276 / 429 | 26 | Pass | 0 | 1 | 4.72 | 270 / 210
7 | Pass | 12 | 3 | 13.77 | 274 / 254 | 27 | Pass | 12 | 3 | 6.6 | Fallback
8 | Pass | 8 | 3 | 13.85 | 273 / 276 | 28 | Pass | 12 | 3 | 7.24 | Fallback
9 | Pass | 12 | 3 | 13.77 | 272 / 186 | 29 | Fail | 0 | 1 | 4.02 | Fallback
10 | Pass | 0 | 1 | 7.15 | 275 / 507 | 30 | Pass | 12 | 3 | 8.13 | 272 / 232
11 | Pass | 0 | 1 | 5.05 | Local | 31 | Pass | 0 | 1 | 4.38 | Fallback
12 | Pass | 0 | 1 | 7.22 | 270 / 184 | 32 | Pass | 0 | 1 | 3.1 | Local
13 | Pass | 12 | 3 | 8.59 | 271 / 172 | 33 | Pass | 0 | 1 | 4.74 | Fallback
14 | Pass | 12 | 3 | 8.19 | 274 / 216 | 34 | Fail | 0 | 1 | 6.59 | 271 / 207
15 | Fail | 0 | 1 | 6.14 | 273 / 238 | 35 | Pass | 12 | 3 | 8.35 | Fallback
16 | Pass | 12 | 3 | 7.63 | Fallback | 36 | Pass | 12 | 3 | 7.79 | Fallback
17 | Pass | 0 | 1 | 4.98 | Fallback | 37 | Pass | 12 | 3 | 5.39 | Fallback
18 | Pass | 0 | 1 | 1.23 | Local | 38 | Pass | 0 | 1 | 4.14 | 275 / 314
19 | Pass | 0 | 1 | 4.1 | 270 / 109 | 39 | Pass | 0 | 1 | 2.76 | Local
20 | Fail | 0 | 1 | 2.93 | Fallback | 40 | Pass | 0 | 1 | 2.48 | Fallback
