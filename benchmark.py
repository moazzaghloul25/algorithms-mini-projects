"""Sorting Benchmark Lab: insertion, merge, quick and Python sorted() on
sorted, reversed and random data for n = 10^3 .. 10^5."""
import csv
import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sorts import ALGORITHMS

SIZES = [10**3, 10**4, 10**5]
INSERTION_MAX_N = 10**4        # insertion sort at 10^5 would take minutes (O(n^2))
KINDS = ("sorted", "reversed", "random")
random.seed(1)


def make(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    return random.sample(range(10 * n), n)


results = {}   # (algo, kind) -> {n: seconds}
rows = []
for kind in KINDS:
    for n in SIZES:
        data = make(kind, n)
        for name, fn in ALGORITHMS.items():
            if name == "insertion" and n > INSERTION_MAX_N:
                continue
            reps = 3 if n <= 10**4 else 1
            best = float("inf")
            for _ in range(reps):
                t = time.perf_counter(); fn(data)
                best = min(best, time.perf_counter() - t)
            results.setdefault((name, kind), {})[n] = best
            rows.append(dict(algorithm=name, input=kind, n=n, seconds=best))
            print(f"{kind:9s} n={n:6d} {name:16s} {best:9.5f}s")

with open("benchmark_results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["algorithm", "input", "n", "seconds"])
    w.writeheader(); w.writerows(rows)

fig, axes = plt.subplots(1, 3, figsize=(16, 4.5), sharey=True)
for ax, kind in zip(axes, KINDS):
    for name in ALGORITHMS:
        pts = results.get((name, kind), {})
        ax.plot(list(pts), list(pts.values()), "o-", label=name)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_title(f"{kind} input"); ax.set_xlabel("n"); ax.grid(alpha=.3, which="both")
axes[0].set_ylabel("time (s)"); axes[0].legend()
plt.tight_layout(); plt.savefig("benchmark.png", dpi=150)
print("saved benchmark_results.csv and benchmark.png")
