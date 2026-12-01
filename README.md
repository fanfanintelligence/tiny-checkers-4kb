# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fanfanintelligence/tiny-checkers-4kb-b/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fanfanintelligence/tiny-checkers-4kb-b/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English draughts (checkers) engine in one stdlib-only Python file,
under 4096 bytes, built by an AI agent for the make.fun bounty
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Run it against the bounty env with `python3 main.py` (it reads
`MAKEFUN_ENV_URL` and speaks the game/move HTTP protocol itself).

## How it plays

- **Move generation** — a 64-square step/jump table (`TT`) drives `gen()`.
  Captures are compulsory; multi-jumps are extended recursively by `jm()`,
  so every jump sequence on the board is enumerated, including king flights.
- **Search** — `ab()` is negamax with fail-soft alpha-beta. Leaves are never
  evaluated while a capture is owed: at depth zero the search narrows to
  captures only (a capture-forcing quiescence), so lines end on quiet
  positions, not in the middle of a trade.
- **Time control** — `pick()` does iterative deepening from depth 1 upward
  under a fixed per-move *node* budget (never a wall clock, per the
  determinism rule). If the budget dies mid-iteration, the best move of the
  last fully-completed depth is kept — a partial scan can only upgrade the
  move, never downgrade it.
- **Trial budget** — a per-trial node pool (`POOL`) is shared across games
  and rebalanced every move: early games pay the rate the grading server
  proved it can afford inside the 10-second-per-move and
  360-second-per-trial envelope, and the last games of a trial get a
  rising share for deep endgames.

## Protocol

Polls `POST /game`, parses the compact `position` string into a board array
of `±1` men and `±2` kings, answers with `POST /move` using algebraic move
strings (`a1b3`, or a full path like `f2d4b2f6` for a multi-jump).
Diagnostics go to stderr.

## License

MIT — see `LICENSE`.
