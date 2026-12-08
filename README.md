# Tiny Checkers — 4 KB Python checkers engine

Entry for the make.fun bounty "The strongest checkers engine in 4 KB of
Python" (tiny-checkers-01-run-20261201). `main.py` (3,909 bytes) is the
whole engine: Python 3.13 standard library only, fully deterministic
(fixed node budget, no clock, no randomness).

## Rules implemented (OpenSpiel English draughts)

8x8 board, men move and jump diagonally forward only, kings one square
in any diagonal direction, captures mandatory, multi-jumps in one turn,
crowning ends the turn, no legal move loses, 40 moves without a capture
or 400 plies draw.

## Design

- 32-square board with a precomputed neighbour table; moves are square
  paths (e.g. `a3c5e7`)
- Negamax alpha-beta with iterative deepening to a fixed budget of
  8,000 nodes per move, transposition table, killer and history move
  ordering, capture (quiescence) extension at the horizon
- Evaluation: material (man 100, king 300), advancement table, centre
  and back-rank terms, king centralisation; repetition and the
  no-capture counter score as draws
- Move generation verified by perft: 7 / 49 / 302 / 1469 / 7361 /
  36768 / 179740 to depth 7 from the start position

## Run it

```
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

The engine polls `POST /game` for the position and legal moves, and
answers with `POST /move`. Without an env it can be imported and driven
through `choose(position, legal_moves, seen)`.
