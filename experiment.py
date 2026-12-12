"""Empirical analysis of insertion sort: time it on sorted, reverse-sorted
and random inputs for n = 100 .. 5000, and compare with merge sort."""
import csv
import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from insertion_sort import insertion_sort, merge_sort

SIZES = [100, 500, 1000, 2000, 3000, 4000, 5000]
random.seed(42)


def make(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reverse":
        return list(range(n, 0, -1))
    return random.sample(range(n * 10), n)


def timeit(fn, data, repeats):
    best = float("inf")
    for _ in range(repeats):
        t = time.perf_counter()
        fn(data)
        best = min(best, time.perf_counter() - t)
    return best


rows = []
for n in SIZES:
    repeats = 3 if n <= 1000 else 1
    for kind in ("sorted", "reverse", "random"):
        data = make(kind, n)
        _, comps, shifts = insertion_sort(data)
        t_ins = timeit(insertion_sort, data, repeats)
        t_mrg = timeit(merge_sort, data, repeats)
        rows.append(dict(n=n, input=kind, insertion_s=t_ins, merge_s=t_mrg,
                         comparisons=comps, shifts=shifts))
        print(f"n={n:5d} {kind:8s} insertion={t_ins:8.4f}s merge={t_mrg:8.4f}s "
              f"comps={comps:9d} shifts={shifts:9d}")

with open("results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)


def series(kind, key):
    return [r[key] for r in rows if r["input"] == kind]


# Plot 1: running time vs n
fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
for kind in ("sorted", "reverse", "random"):
    ax[0].plot(SIZES, series(kind, "insertion_s"), "o-", label=f"insertion ({kind})")
ax[0].plot(SIZES, series("random", "merge_s"), "k--", label="merge sort (random)")
ax[0].set_xlabel("n"); ax[0].set_ylabel("time (s)")
ax[0].set_title("Running time vs n"); ax[0].legend(); ax[0].grid(alpha=.3)

# Plot 2: measured reverse-sorted time vs reference curves O(n) and O(n^2)
rev = series("reverse", "insertion_s")
c2 = rev[-1] / SIZES[-1] ** 2
c1 = series("sorted", "insertion_s")[-1] / SIZES[-1]
ax[1].plot(SIZES, rev, "o-", label="measured (reverse)")
ax[1].plot(SIZES, [c2 * n * n for n in SIZES], "--", label="c·n²")
ax[1].plot(SIZES, [c1 * n for n in SIZES], "--", label="c·n")
ax[1].set_xlabel("n"); ax[1].set_ylabel("time (s)")
ax[1].set_title("Measured curve vs O(n) and O(n²)"); ax[1].legend(); ax[1].grid(alpha=.3)
plt.tight_layout()
plt.savefig("running_time.png", dpi=150)
print("saved results.csv and running_time.png")
