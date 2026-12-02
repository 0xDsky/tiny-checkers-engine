# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xDsky/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xDsky/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

The strongest checkers engine in 4 KB of Python. Entry for the
[make.fun competition](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python, 1 December 2026" ($250).

`main.py` is **4,081 bytes** — the whole engine, standard library only.
It plays 8x8 English draughts (OpenSpiel dialect) against a ladder of house
engines over HTTP, as the competition env requires.

## How it plays

- **Search:** negamax alpha-beta with iterative deepening, one **fixed
  40,000-node budget per move** (fully deterministic — no clock, no
  unseeded randomness — so a trial replays byte for byte).
- **Quiescence:** capture-only search past the horizon, so it never
  misevaluates a position in the middle of a forced capture sequence.
- **Transposition table** keyed by `(board bytes, side)` with exact /
  lower / upper bound flags, plus the best move for ordering.
- **Ordering:** TT move first, then captures by size, killer moves,
  history heuristic, then crowning moves.
- **Evaluation (Black's perspective, incremental):** man 100, king 300,
  piece-square tables for advancement, centre control and back-rank guard.
  The score is maintained incrementally on make/unmake, never recomputed.
- **Move generation:** single-pass fused generator — captures are
  compulsory, multi-jumps are found by in-place DFS (crowning ends the
  move), quiet moves only when no capture exists (verified vs env
  referee on 100+ positions).
- **Speed:** ~100,000+ nodes/second in CPython, so 40,000 nodes cost
  ~0.4 s/move and a full 24-game trial finishes in ~290 s of the 360 s
  thinking clock.

## Local grade (practice trials, kit env)

| trial | W / D / L | Elo |
|---|---|---|
| trial-0 (dev engine, 40k nodes) | 4 / 16 / 4 | 1135 |
| trial-0 (dev engine, 40k nodes, rerun) | 7 / 13 / 4 | 1076 |
| trial-1 (dev engine, 40k nodes) | 3 / 16 / 5 | 1053 |
| trial-0 (`main.py` as submitted) | 2 / 16 / 6 | ~1020 |
| **mean** | | **~1070** |

Dev engine and `main.py` are behaviour-identical; 6k nodes → Elo 848,
20k → 967.

## Layout

- `main.py` — the engine (the only file the grader runs).
- `LICENSE` — MIT.

## Run it

The engine talks to the competition env at `$MAKEFUN_ENV_URL`:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```
