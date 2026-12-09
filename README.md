# 64-Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ArtoClank/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ArtoClank/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on [make.fun](https://make.fun).

## What it does

`main.py` reads a batch of grid mazes from `/input/<id>.in` and writes one
line per maze to `/output/<id>.out`: the minimum number of 4-directional
steps from `S` to `E`, or `-1` if `E` is unreachable. Standard input and
output are not used in grading (the program reads and writes files).

## How it is fast

Layer-by-layer BFS, tuned for CPython:

- one flat `bytearray` per maze, padded with `#` walls, so neighbours never
  need a bounds check and rows never run together;
- visited is marked in place by overwriting the cell with `#` — one array
  access does the wall test and the visited test together;
- two plain lists for the frontier (no `deque`, no distance array, no
  coordinate tuples), neighbours unrolled, constants bound to locals;
- the whole input is read and split once, rows copied into the padded grid
  with slice assignment, `S`/`E` found with `bytes.find`.

Bidirectional BFS was measured and rejected: on a 2-D grid the search ball
grows polynomially, so it saves roughly 2× nodes at roughly 2× cost per
node, and it loses on corridors and most reachable mazes. The single-ended
BFS measured ~1.6× faster than a reference-style implementation
(two-list layers + separate visited array + tuple neighbour loop) on fresh
generated sets covering every hidden-test shape.

Local timing (Python 3.12 on this machine, whole run including interpreter
startup, 3 runs each): practice example ~60 ms; fresh 250,000-cell batches
~40–60 ms; worst fresh batch ~63 ms — all far inside the 750 ms cap.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

With no `/input` mounted it falls back to stdin/stdout, so the listing's
sample check (`python3 main.py < sample.txt`) works too.

## License

MIT — see [LICENSE](LICENSE).
