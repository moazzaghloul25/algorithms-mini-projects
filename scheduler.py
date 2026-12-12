"""Task Scheduler: simulates an OS scheduler that always runs the highest-priority
ready task, using a max-heap (INSERT and EXTRACT-MAX)."""
import random
from dataclasses import dataclass
from max_heap import MaxHeap


@dataclass
class Task:
    name: str
    priority: int      # larger = more urgent
    burst: int         # CPU time units needed
    arrival: int       # time the task becomes ready


def simulate(tasks, verbose=True):
    """Non-preemptive priority scheduling. Returns a list of finished-task records."""
    pending = sorted(tasks, key=lambda t: t.arrival)
    ready = MaxHeap()
    clock, i, done = 0, 0, []

    def log(msg):
        if verbose:
            print(f"[t={clock:3d}] {msg}")

    while i < len(pending) or not ready.is_empty():
        # INSERT every task that has arrived
        while i < len(pending) and pending[i].arrival <= clock:
            t = pending[i]; i += 1
            ready.insert(t.priority, t)
            log(f"INSERT      {t.name} (priority {t.priority}, burst {t.burst})")
        if ready.is_empty():                       # CPU idle: jump to next arrival
            clock = pending[i].arrival
            continue
        prio, task = ready.extract_max()           # EXTRACT-MAX
        log(f"EXTRACT-MAX {task.name} (priority {prio}) -> running")
        start = clock
        clock += task.burst
        done.append(dict(name=task.name, priority=prio, arrival=task.arrival,
                         start=start, finish=clock,
                         waiting=start - task.arrival))
    return done


def summary(done):
    avg_wait = sum(d["waiting"] for d in done) / len(done)
    print("\nname        prio arrive start finish wait")
    for d in done:
        print(f"{d['name']:<11} {d['priority']:>4} {d['arrival']:>6} {d['start']:>5} "
              f"{d['finish']:>6} {d['waiting']:>4}")
    print(f"\nAverage waiting time: {avg_wait:.2f}")


if __name__ == "__main__":
    demo = [
        Task("compile", 3, 5, 0),
        Task("email-sync", 1, 3, 0),
        Task("video-call", 9, 4, 1),
        Task("backup", 2, 6, 2),
        Task("antivirus", 5, 2, 3),
        Task("editor", 7, 1, 4),
    ]
    summary(simulate(demo))
