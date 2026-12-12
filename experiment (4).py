"""Heap-based ready queue vs a plain unsorted list (scan for max): time to insert
n tasks and extract all of them."""
import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from max_heap import MaxHeap

random.seed(3)
SIZES = [1000, 2000, 5000, 10000, 20000]


def run_heap(prios):
    h = MaxHeap()
    for i, p in enumerate(prios):
        h.insert(p, i)
    while not h.is_empty():
        h.extract_max()


def run_list(prios):
    a = list(prios)
    while a:
        a.remove(max(a))          # O(n) scan + O(n) remove


th, tl = [], []
for n in SIZES:
    prios = [random.randint(0, 10**6) for _ in range(n)]
    t = time.perf_counter(); run_heap(prios); th.append(time.perf_counter() - t)
    t = time.perf_counter(); run_list(prios); tl.append(time.perf_counter() - t)
    print(f"n={n:6d}  heap={th[-1]:.4f}s  list={tl[-1]:.4f}s")

plt.figure(figsize=(6, 4))
plt.plot(SIZES, th, "o-", label="max-heap  O(n log n)")
plt.plot(SIZES, tl, "s-", label="unsorted list  O(n²)")
plt.xlabel("number of tasks n"); plt.ylabel("time (s)")
plt.title("Insert n tasks + extract all"); plt.legend(); plt.grid(alpha=.3)
plt.tight_layout(); plt.savefig("scheduler_scaling.png", dpi=150)
