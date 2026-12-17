# Fastest Python 3.13 Maze Shortest-Path Solver

[![Competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/tanakatsu33/maze-shortest-py-20261218b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/tanakatsu33/maze-shortest-py-20261218b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

`main.py` finds the shortest 4-directional path from `S` to `E` in each maze of the input
file and writes one line per maze (`-1` when unreachable). Standard library only.

## How it works

- The whole input is read as bytes and split into mazes on blank lines.
- Each maze becomes one flat byte grid padded with a one-cell wall border, so the four
  neighbours of cell `i` are `i-W`, `i+W`, `i-1`, `i+1` with no bounds checks.
- Bidirectional BFS over a single distance list: start side stores positive values,
  exit side negative values, unvisited cells 0, walls 1. The smaller frontier is expanded
  one level at a time; reaching a cell of the other side fixes the answer (minimum over the level).
- Neighbour expansion is unrolled (no tuples, no inner loop).

## Run

```sh
python3 -P -s main.py                      # reads /input/<name>.in, writes /output/<name>.out
python3 -P -s main.py in.in out.out        # local override
```

Tests: `python3 tests/fuzz.py` (random cross-check against a plain BFS), `python3 tests/big.py`
(large open grids and a long serpentine), and `tests/edge.in` / `tests/edge.expected`.
