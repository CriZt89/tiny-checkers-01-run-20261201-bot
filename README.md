# Tiny checkers engine

`main.py` is the whole engine (under 4,096 bytes, Python 3.13, standard
library only). It plays through the env: `POST /game`, then one legal
move per `POST /move` until the trial is done.

Search: negamax alpha-beta with a transposition table, iterative
deepening to depth 10 under a fixed 25,000-node budget per move, with
capture quiescence (a leaf is never a position with a capture to make).
Evaluation: material (man 100, king 300) plus advancement, centre and
back-rank terms. No clock is read: the node budget alone sizes the
search, so a replay plays the same moves.
