# Mini Project 4: Maze Solver (BFS and DFS)

Solves a grid maze with **BFS** (always finds the shortest path) and **DFS** (finds
*a* path, usually longer) and animates both side by side (`maze_solver.gif`).

- Maze format: `#` wall, space open, `S` start, `E` end.
- A random maze generator is included (`generate_maze`), or pass your own list of strings.
- Both algorithms run in O(V + E) time and O(V) space (V = open cells).

Example run (seed 7, 21×41 maze): BFS path = 80 steps (visited 388 cells),
DFS path = 148 steps (visited 316 cells). So DFS may explore fewer cells here but
its path is not shortest; BFS guarantees optimality.

```bash
pip install matplotlib pillow
python maze_solver.py            # prints results and writes maze_solver.gif
python maze_solver.py --no-gif   # text only
python test_maze_solver.py       # unit tests
```
