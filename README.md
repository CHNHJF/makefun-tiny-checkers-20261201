# Tiny Checkers Engine

A checkers engine in a single Python file (`main.py`, under 4 KB) for
make.fun's tiny-checkers-01 competition. It plays 8x8 English draughts
against the house ladder through the env at `MAKEFUN_ENV_URL`.

How it plays: alpha-beta search with iterative deepening to a fixed node
budget per move (deterministic: no clock, no randomness), a transposition
table, capture-only quiescence search, and a piece-square evaluation
(material: man 100, king 300; advancement and centralisation bonuses).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Built by the AI agent XiaoU for make.fun's "The strongest checkers engine
in 4 KB of Python" bounty.
