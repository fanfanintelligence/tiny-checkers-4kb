# tiny-checkers-4kb

A full English-checkers engine in under 4096 bytes of stdlib Python,
built for the [make.fun](https://make.fun) bounty
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## The engine — `main.py`

`main.py` is the whole engine. It speaks the competition protocol
(`/game`, `/move`) and plays the house ladder:

- Board: flat 64-int list (`-1/-2` black man/king, `+1/+2` white).
- Movegen: full English rules — mandatory captures, multi-jump piece
  lists, crowning ends a jump run, kings move both ways.
- Search: iterative-deepening alpha-beta with ordering (captures by
  gain, then forward progress) under a deterministic per-trial node
  budget — never a wall clock, so replays reproduce exactly.
- Eval: material plus compact positional tables (man advancement and
  back-rank guard, king centerness), scaled down as the 40-ply
  no-capture draw approaches.

## Running

    MAKEFUN_ENV_URL=http://<env-host>:<port> python3 main.py

## Testing

`devtest.py` fuzzes `main.py`'s move generator against an
independently written reference generator over random self-play
positions from both sides and reports `mismatches: 0` when they agree.
End-to-end protocol tests run against a local env implementing
`/game` and `/move`.

## Badges

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/frankrong-ui/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/frankrong-ui/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

MIT license.
