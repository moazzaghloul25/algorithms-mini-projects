# Sorting Benchmark Lab: Report

## 1. Problem
Compare insertion sort, merge sort, quicksort and Python's built-in `sorted()` on
sorted, reversed and random data for n = 10³, 10⁴, 10⁵.

## 2. Method
- `sorts.py`: insertion sort; top-down merge sort; randomized quicksort with
  3-way partitioning (random pivot, so sorted/reversed/duplicate inputs do not
  trigger O(n²)); `sorted()` is Timsort (C implementation).
- `benchmark.py` times each algorithm with `time.perf_counter` (best of 3 for n ≤ 10⁴,
  one run for 10⁵), seed fixed. Insertion sort is skipped at n = 10⁵ because it would
  take minutes (O(n²)). Raw data: `benchmark_results.csv`; plot: `benchmark.png`.

## 3. Complexity
| Algorithm | Best | Average | Worst | Extra space |
|---|---|---|---|---|
| Insertion | O(n) | O(n²) | O(n²) | O(1) |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick (random pivot) | O(n log n) | O(n log n) | O(n²) (very unlikely) | O(log n) |
| Timsort (`sorted`) | O(n) | O(n log n) | O(n log n) | O(n) |

## 4. Results (seconds)
| Input | n | Insertion | Merge | Quick | `sorted()` |
|---|---|---|---|---|---|
| sorted | 10⁴ | 0.0006 | 0.0088 | 0.0138 | 0.00004 |
| sorted | 10⁵ | skipped | 0.1116 | 0.1687 | 0.0013 |
| reversed | 10⁴ | 2.2931 | 0.0089 | 0.0128 | 0.00005 |
| reversed | 10⁵ | skipped | 0.1070 | 0.1694 | 0.0013 |
| random | 10³ | 0.0103 | 0.0012 | 0.0011 | 0.00007 |
| random | 10⁴ | 1.2303 | 0.0138 | 0.0145 | 0.0012 |
| random | 10⁵ | skipped | 0.2062 | 0.2229 | 0.0229 |

![benchmark](benchmark.png)

## 5. Analysis
- **Insertion sort** is the fastest of the pure-Python sorts on already sorted data
  (linear), but on reversed data going from n = 10³ to 10⁴ (10× larger) makes it
  ≈ 117× slower (0.0195 → 2.29 s): the quadratic signature (expected ≈ 100×).
- **Merge sort and quicksort** grow roughly 10–15× per 10× increase in n,
  consistent with n log n. They are within ~1.5× of each other; merge sort is
  slightly faster in Python because quicksort does more element swaps in
  interpreted code.
- **`sorted()`** wins everywhere (10–100× faster) because it is implemented in C
  and Timsort detects existing runs, so sorted and reversed inputs are O(n).
  Even on random data it is ~9× faster than our merge sort at n = 10⁵.
- Input order barely matters for merge sort and randomized quicksort, but matters a
  lot for insertion sort and Timsort.

## 6. Conclusion
Use the built-in `sorted()` in real code. Among hand-written algorithms,
O(n log n) sorts are mandatory beyond a few thousand elements, while insertion sort
is only worthwhile for tiny or nearly sorted inputs (and as the base case of hybrid sorts).
