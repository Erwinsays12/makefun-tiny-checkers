# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Erwinsays12/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Erwinsays12/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the make.fun bounty
"The strongest checkers engine in 4 KB of Python". It plays 8x8 English
draughts through the env: iterative-deepening alpha-beta with a fixed
node budget, transposition table, capture-only quiescence and a
material plus piece-square evaluation. No model calls, no clock in the
search, fully deterministic.
