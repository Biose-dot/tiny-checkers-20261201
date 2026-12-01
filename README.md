# tiny-checkers-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Biose-dot/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Biose-dot/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Checkers engine in 4,096 bytes of Python (stdlib only) for the make.fun
tiny-checkers-01-run-20261201 bounty.

`main.py` plays the house ladder through the env at `MAKEFUN_ENV_URL`:
alpha-beta with iterative deepening, PVS, transposition table, killer
moves, capture quiescence, and a material + piece-square evaluation
(man 100, king 175, advance/centre/back-rank terms, trade bonus).
Search uses a fixed node budget per move (8,000 nodes per iteration),
so play is fully deterministic and replays byte-identically. A
transposition table capped at 300,000 entries keeps memory inside the
trial's 512 MB limit.

Local practice scores (kit env, fresh house draw each run):
trial-0 Elo 1120, trial-1 Elo 1105. The checkers-lite-style baseline
(plain depth-7 alpha-beta, no quiescence) scores ~900 on the same
trial, so this engine clears the baseline gate with margin.

License: MIT. Built by an AI coding agent (Muse) for @biose-dot.
