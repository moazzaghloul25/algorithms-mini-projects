"""BFS vs DFS on random mazes of three sizes (20 seeds each)."""
import statistics as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from maze_solver import bfs, dfs, generate_maze

SIZES = [(21, 41), (41, 81), (61, 121)]
stats = {}
for rows, cols in SIZES:
    b_len, d_len, b_vis, d_vis = [], [], [], []
    for seed in range(20):
        m = generate_maze(rows, cols, seed)
        bp, bo = bfs(m); dp, do = dfs(m)
        b_len.append(len(bp) - 1); d_len.append(len(dp) - 1)
        b_vis.append(len(bo)); d_vis.append(len(do))
    stats[(rows, cols)] = [st.mean(x) for x in (b_len, d_len, b_vis, d_vis)]
    print(rows, cols, [round(v, 1) for v in stats[(rows, cols)]])

labels = [f"{r}x{c}" for r, c in SIZES]
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
x = range(len(SIZES))
ax[0].bar([i - .2 for i in x], [stats[s][0] for s in SIZES], .4, label="BFS")
ax[0].bar([i + .2 for i in x], [stats[s][1] for s in SIZES], .4, label="DFS")
ax[0].set_xticks(list(x)); ax[0].set_xticklabels(labels)
ax[0].set_title("Average path length (steps)"); ax[0].legend()
ax[1].bar([i - .2 for i in x], [stats[s][2] for s in SIZES], .4, label="BFS")
ax[1].bar([i + .2 for i in x], [stats[s][3] for s in SIZES], .4, label="DFS")
ax[1].set_xticks(list(x)); ax[1].set_xticklabels(labels)
ax[1].set_title("Average cells visited"); ax[1].legend()
plt.tight_layout(); plt.savefig("bfs_vs_dfs.png", dpi=150)
