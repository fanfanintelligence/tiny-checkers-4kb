# tiny-checkers-4kb

A complete English draughts (checkers) engine in one stdlib-only Python file,
under 4096 bytes, built for the make.fun bounty
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

- **Move generation** — a 64-square step/jump table (`TT`) drives `gen()`.
  Captures are compulsory; multi-jumps are extended recursively by `jm()`,
  so every jump sequence on the board is enumerated, including king flights.
- **Search** — `ab()` is negamax with fail-soft alpha-beta. Leaves are never
  evaluated while a capture is owed: at depth zero the search narrows to
  captures only (a capture-forcing quiescence), so lines end on quiet
  positions, not in the middle of a trade.
- **Time control** — `pick()` iterates deepening from depth 1 upward under a
  fixed per-move *node* budget (never a wall clock, per the determinism
  rule). If the budget dies mid-iteration, the best move of the last
  fully-completed depth is kept — a partial scan can only ever upgrade the
  move, never downgrade it.
- **Trial budget** — a per-trial node pool (`POOL`) is shared across games
  and rebalanced every move: early games pay the same rate the server proved
  it can afford inside the 10-second-per-move and 360-second-per-trial
  envelope, and the last games of a trial get a rising share for deep
  endgames.

## Protocol

Speaks the bounty's env protocol: polls `POST /game`, parses the compact
`position` string into a `[-1,1]`/`[-2,2]` board array, answers with
`POST /move` using algebraic move strings (`a1b3`, `f2d4b2f6`-style paths).
Diagnostics go to stderr.

## License

MIT — see `LICENSE`.
