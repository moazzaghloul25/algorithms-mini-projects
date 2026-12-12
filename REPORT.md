# Empirical Analysis of Insertion Sort

## 1. Problem
How does insertion sort behave on sorted, reverse-sorted and random inputs, and
how does it compare with merge sort? We measure running time, comparisons and shifts.

## 2. Method
- `insertion_sort.py` returns the sorted list plus the number of **comparisons** and **shifts**.
- `experiment.py` times n = 100, 500, 1000, 2000, 3000, 4000, 5000 on three input types
  using `time.perf_counter` (best of 3 for n ≤ 1000, single run above). Random seed = 42.
- Merge sort is timed on the same inputs. Raw numbers: `results.csv`; plot: `running_time.png`.

## 3. Complexity (theory)
| Input | Comparisons | Shifts | Time |
|---|---|---|---|
| Sorted (best) | n − 1 | 0 | Ω(n) |
| Reverse (worst) | n(n−1)/2 | n(n−1)/2 | O(n²) |
| Random (average) | ≈ n²/4 | ≈ n²/4 | Θ(n²) |

The cost is driven by the **number of shifts** (inversions in the input): every
inversion is removed by exactly one shift, so time = Θ(n + inversions).
Space is O(1): the sort is in place.

## 4. Experiments (selected results)
| n | sorted (s) | random (s) | reverse (s) | merge sort (s) |
|---|---|---|---|---|
| 100 | 0.0000 | 0.0001 | 0.0003 | 0.0001 |
| 1000 | 0.0001 | 0.0200 | 0.0390 | 0.0010 |
| 2000 | 0.0001 | 0.0760 | 0.1482 | 0.0016 |
| 5000 | 0.0004 | 0.4420 | 0.9289 | 0.0047–0.0071 |

Operation counts match the theory exactly: for n = 5000 reverse-sorted there are
12,497,500 = 5000·4999/2 comparisons and shifts; random input needs about half of
that (6,121,585 shifts ≈ n²/4); sorted input needs 4,999 comparisons and 0 shifts.

![running time](running_time.png)

## 5. Analysis
- **Sorted:** time grows linearly (0.0004 s at n = 5000), matching Ω(n).
- **Reverse:** doubling n from 1000 to 2000 multiplies time by ≈ 3.8 (0.039 → 0.148),
  and 2500→5000-style growth keeps ≈ 4×: the quadratic signature. The measured curve
  follows `c·n²` and not `c·n`.
- **Random:** about half the reverse-sorted time, because on average half of the pairs are inversions.
- **vs merge sort:** at n = 5000 insertion sort on random data is ~60–90× slower than
  merge sort; at n = 100 they are about equal, since insertion sort has tiny constants.

## 6. Conclusion
Insertion sort is excellent for **small or nearly sorted** inputs (linear time, O(1)
extra memory, stable), but impractical for large random inputs because its O(n²)
shifts explode. Merge sort's O(n log n) wins as n grows, at the cost of O(n) extra
space. A good practical choice is a hybrid: merge/quick sort that switches to
insertion sort for small sub-arrays.
