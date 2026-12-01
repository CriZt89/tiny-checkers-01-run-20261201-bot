# tiny-checkers-01-run-20261201-bot

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/CriZt89/tiny-checkers-01-run-20261201-bot/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/CriZt89/tiny-checkers-01-run-20261201-bot/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4,096 bytes of Python: negamax alpha-beta with a transposition table, iterative deepening to depth 10 under a fixed 25,000-node budget per move, with capture quiescence. Evaluation: material (man 100, king 300) plus advancement, centre and back-rank terms. No clock is read: the node budget alone sizes the search, so a replay plays the same moves. It plays English draughts through the kit env (`POST /game`, then one legal move per `POST /move`); practice mean around 1,000 Elo.

## Run it

The grader starts the kit's env server, which sets `MAKEFUN_ENV_URL`, then runs `main.py` (Python 3.13, standard library only):

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0mvqyv2b&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
