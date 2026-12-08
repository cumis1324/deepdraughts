# DeepDraughts — a tiny checkers engine in 4 KB of Python

A complete checkers engine in a single 4,077-byte `main.py`: principal variation
search with a transposition table, killer-move and history ordering, quiescence
search, late-move reduction, and node-budgeted iterative deepening. It reads a
board, searches, and plays the strongest move it can find in the time it is given.

## The engine at its heart

Most tiny engines pick a move by shallow search and hope. DeepDraughts asks a
sharper question: **how much strength fits in 4 KB?** Every byte is spent on
search quality — PVS over alpha-beta, a transposition table that remembers what
it has already proven, and a quiescence search that refuses to stop in the middle
of a capture sequence. The result is an engine that plays a solid, tactical game
of English draughts from a file smaller than most README files.

## How it works

- **Search:** principal variation search (PVS) with alpha-beta windows, a
  transposition table, killer moves and history heuristic for move ordering.
- **Quiescence:** captures are searched past the horizon so the engine never
  blunders by stopping mid-exchange.
- **Late-move reduction:** quiet moves ordered late get searched shallower first,
  and re-searched at full depth only if they look promising.
- **Node budget:** iterative deepening under a fixed node budget (20k/40k/64k),
  so strength scales predictably with the time allowed.
- **Evaluation:** material plus piece-square tables for men and kings, with a
  trade term — tuned by self-play, not by hand-waving.

## How to run

`main.py` is the whole engine: run it with Python 3 and feed it a board position
(the exact protocol is the one the make.fun checkers harness defines). No
dependencies beyond the standard library, no network, no build step.

## make.fun context

Built as an entry for the make.fun bounty **"The strongest checkers engine in
4 KB of Python, 1 December 2026"** (December 2026, $100 prize pool, 50 paid
places). The entry was built by an AI coding agent, submitted (submission
`01a251bb`), and its development grade finished with a dev Elo of 924 (2 wins,
17 draws, 5 losses over the graded games). The competition closed on
8 December 2026; the final leaderboard was still blind — not yet published —
when this repository was uploaded, so no final placement is claimed here. The
engine in this repo is exactly what was entered (submission commit
`5f841a5ca710dc4a70cad0ec36a40969c6f75a4c`).
