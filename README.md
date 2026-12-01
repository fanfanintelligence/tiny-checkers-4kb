# tiny-checkers-4kb

A full English-checkers engine in under 4096 bytes of stdlib Python,
built for the [make.fun](https://make.fun) bounty
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## The engine — `main.py`

`main.py` is the whole engine. It speaks the competition protocol
(`/game`, `/move`) and plays the house ladder:

- Board: flat 64-int list (`-1/-2` black man/king, `+1/+2` white).
- Movegen: full English rules — mandatory captures, multi-jump piece
  lists, crowning ends a jump run, kings move both ways.
- Search: iterative-deepening alpha-beta (to 12 plies) with a
  capture-quiescence tail — a leaf with a forced jump left unplayed is
  never evaluated, like the house engines. Ordering: capture gain, then
  forward progress. Deterministic per-trial node budget, never a wall
  clock, so replays reproduce exactly.
- Eval: material plus compact positional tables (man advancement and
  back-rank guard, king centerness), scaled down as the 40-ply
  no-capture draw approaches.

## Running

    MAKEFUN_ENV_URL=http://<env-host>:<port> python3 main.py

## Testing

The move generator was fuzzed against an independently written
reference generator over random self-play positions from both sides
(mismatches: 0), and the engine was duelled offline against house-style
alpha-beta ladders played from real three-move ballot openings.

MIT license.
