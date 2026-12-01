# Checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/smokerpm/checkers-engine-4kb-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/smokerpm/checkers-engine-4kb-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

English draughts engine for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

`main.py` (3,505 bytes) is the whole engine: deterministic alpha-beta
search (16,000 fixed nodes/move, iterative deepening + quiescence through
forced captures), transposition table, material + advancement eval.
Python 3.13 standard library only; talks to the env over HTTP only.

Run: `python3 -P -s main.py` (the harness runs it against the env at `$MAKEFUN_ENV_URL`).
