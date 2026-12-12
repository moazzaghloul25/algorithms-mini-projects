"""Maze Solver: solve a grid maze with BFS (shortest path) and DFS (any path),
and animate both side by side.

Maze format: list of strings, '#' = wall, ' ' = open, 'S' = start, 'E' = end.
"""
import random
import sys
from collections import deque

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def find(maze, ch):
    for r, row in enumerate(maze):
        c = row.find(ch)
        if c != -1:
            return (r, c)
    raise ValueError(f"maze has no '{ch}'")


def neighbors(maze, cell):
    r, c = cell
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] != "#":
            yield (nr, nc)


def _build_path(parent, end):
    path, cur = [], end
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]


def bfs(maze):
    """Returns (path or None, visit_order). Path is the SHORTEST one. O(V+E)."""
    start, end = find(maze, "S"), find(maze, "E")
    parent, order = {start: None}, []
    q = deque([start])
    while q:
        cur = q.popleft()
        order.append(cur)
        if cur == end:
            return _build_path(parent, end), order
        for nb in neighbors(maze, cur):
            if nb not in parent:
                parent[nb] = cur
                q.append(nb)
    return None, order


def dfs(maze):
    """Returns (path or None, visit_order). Path is A path, not necessarily shortest. O(V+E)."""
    start, end = find(maze, "S"), find(maze, "E")
    parent, order = {start: None}, []
    stack = [start]
    visited = set()
    while stack:
        cur = stack.pop()
        if cur in visited:
            continue
        visited.add(cur)
        order.append(cur)
        if cur == end:
            return _build_path(parent, end), order
        for nb in neighbors(maze, cur):
            if nb not in visited:
                parent[nb] = cur
                stack.append(nb)
    return None, order


def generate_maze(rows=21, cols=41, seed=7):
    """Random perfect-ish maze using iterative DFS carving, plus a few extra holes
    so that BFS and DFS can produce different paths. rows/cols must be odd."""
    rnd = random.Random(seed)
    g = [["#"] * cols for _ in range(rows)]
    stack = [(1, 1)]
    g[1][1] = " "
    while stack:
        r, c = stack[-1]
        opts = [(r + dr * 2, c + dc * 2, dr, dc) for dr, dc in DIRS
                if 0 < r + dr * 2 < rows - 1 and 0 < c + dc * 2 < cols - 1
                and g[r + dr * 2][c + dc * 2] == "#"]
        if not opts:
            stack.pop(); continue
        nr, nc, dr, dc = rnd.choice(opts)
        g[r + dr][c + dc] = " "; g[nr][nc] = " "
        stack.append((nr, nc))
    for _ in range(rows * cols // 25):             # knock out walls -> loops
        r, c = rnd.randrange(1, rows - 1), rnd.randrange(1, cols - 1)
        g[r][c] = " "
    g[1][1] = "S"; g[rows - 2][cols - 2] = "E"
    return ["".join(row) for row in g]


def render(maze, path):
    cells = set(path or [])
    out = []
    for r, row in enumerate(maze):
        out.append("".join("." if (r, c) in cells and ch == " " else ch
                           for c, ch in enumerate(row)))
    return "\n".join(out)


def animate(maze, filename="maze_solver.gif", step=4):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, PillowWriter

    results = {"BFS (shortest)": bfs(maze), "DFS (any path)": dfs(maze)}
    rows, cols = len(maze), len(maze[0])
    fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
    n_frames = max(len(o) for _, o in results.values()) // step + 12
    artists = []
    for ax, (name, (path, order)) in zip(axes, results.items()):
        grid = [[1 if ch == "#" else 0 for ch in row] for row in maze]
        ax.imshow(grid, cmap="Greys", vmin=0, vmax=1.4)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(f"{name}: visited {len(order)}, path {len(path) if path else '-'}")
        artists.append((ax, path, order))
    for ax, _, _ in artists:
        for ch, col in (("S", "green"), ("E", "red")):
            r, c = find(maze, ch)
            ax.plot(c, r, "s", color=col, ms=6)

    def update(f):
        for ax, path, order in artists:
            k = min(len(order), (f + 1) * step)
            ys, xs = zip(*order[:k])
            for ln in list(ax.lines)[2:]:
                ln.remove()
            ax.plot(xs, ys, "s", color="#8ecae6", ms=4, alpha=.8)
            if k == len(order) and path:
                py, px = zip(*path)
                ax.plot(px, py, "-", color="orange", lw=2.5)
        return []

    FuncAnimation(fig, update, frames=n_frames, blit=False).save(
        filename, writer=PillowWriter(fps=12))
    plt.close(fig)
    print("saved", filename)


if __name__ == "__main__":
    maze = generate_maze()
    for name, algo in (("BFS", bfs), ("DFS", dfs)):
        path, order = algo(maze)
        print(f"{name}: path length = {len(path) - 1} steps, cells visited = {len(order)}")
    print("\nBFS shortest path:\n" + render(maze, bfs(maze)[0]))
    if "--no-gif" not in sys.argv:
        animate(maze)
