# Mini Project 3: Task Scheduler (max-heap)

Simulates an OS scheduler: ready tasks are kept in a hand-written array-based
**max-heap** keyed by priority; the CPU repeatedly does **EXTRACT-MAX** to pick the
next task, and new arrivals are added with **INSERT**. Ties are FIFO.

| Operation | Cost |
|---|---|
| INSERT | O(log n) |
| EXTRACT-MAX | O(log n) |
| PEEK | O(1) |

```bash
python scheduler.py        # demo with 6 tasks, prints the schedule
python test_scheduler.py   # unit tests
```
Files: `max_heap.py` (heap), `scheduler.py` (simulation), `test_scheduler.py`.
