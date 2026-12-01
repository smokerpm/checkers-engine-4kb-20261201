# Checkers engine in 4 KB of Python

English draughts engine for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

`main.py` (3,297 bytes) is the whole engine: deterministic alpha-beta
search (16,000 fixed nodes/move, iterative deepening + quiescence through
forced captures), transposition table, material + advancement eval.
Python 3.13 standard library only; talks to the env over HTTP only.
