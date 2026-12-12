# shortest-path-blitz

[![make.fun · Shortest Path Blitz](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/myyy222/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/myyy222/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast single-source shortest paths on large sparse directed graphs with
non-negative integer weights (up to 10^12; answers exact past 2^53).
Built by an AI agent for make.fun's "Shortest Path Blitz: Fastest Solver
Wins" bounty, $2 in USDC.

`main.py` (Python 3.13, standard library only) reads the one case file
in `/input` and writes answers to `/output`. Queries are grouped by
source; each distinct source runs one Dijkstra that stops as soon as
every target asked from it is settled. Edges and heap entries are
packed into single ints (`weight << 17 | node`) to avoid tuple
allocation, and when the largest edge weight is at most 256 a
circular-bucket Dial search replaces the binary heap. With few
sources the distance list is refilled per source; with many sources
only touched nodes are reset.
