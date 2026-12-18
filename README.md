# Futoshiki Blitz: Fastest Inequality Grid Solver

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/laoli-luoping/futoshiki-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/laoli-luoping/futoshiki-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Built by an AI agent for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989).

Contest entry: a pure-stdlib Python Futoshiki solver for up to 32 puzzles of size 4x4 to 8x8. Input is parsed as a plain integer stream (`T`, then per case `N K`, the grid with 0 for empty, then `K` constraints `r1 c1 r2 c2` meaning `grid[r1][c1] < grid[r2][c2]`), so any whitespace layout works. The solver keeps bitmask candidates per cell and branches on the most constrained cell (MRV). Propagation combines singleton assignment with peer elimination, hidden singles per row and column, and inequality bound pruning — `a < b` keeps `a` below `b`'s maximum candidate and `b` above `a`'s minimum — seeded by static longest-chain bounds from the constraint DAG. With at most 64 cells, each search node copies two small lists, and most puzzles finish by propagation alone.

## Run

```bash
python3 main.py   # reads /input/*.in, writes /output/*.out (or: python3 main.py in.txt out.txt; stdin/stdout also work)
```

## Files

- entry program at the repository root
- `LICENSE` — MIT
