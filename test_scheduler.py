import random
import unittest
from max_heap import MaxHeap
from scheduler import Task, simulate


class TestHeap(unittest.TestCase):
    def test_extract_order(self):
        h = MaxHeap()
        data = [random.randint(0, 100) for _ in range(500)]
        for x in data:
            h.insert(x, x)
        out = [h.extract_max()[0] for _ in range(len(data))]
        self.assertEqual(out, sorted(data, reverse=True))

    def test_fifo_on_ties(self):
        h = MaxHeap()
        for name in "abc":
            h.insert(1, name)
        self.assertEqual([h.extract_max()[1] for _ in range(3)], ["a", "b", "c"])

    def test_empty_errors(self):
        with self.assertRaises(IndexError):
            MaxHeap().extract_max()


class TestScheduler(unittest.TestCase):
    def test_highest_priority_first(self):
        done = simulate([Task("lo", 1, 2, 0), Task("hi", 9, 2, 0)], verbose=False)
        self.assertEqual([d["name"] for d in done], ["hi", "lo"])

    def test_idle_gap(self):
        done = simulate([Task("a", 1, 2, 0), Task("b", 1, 2, 10)], verbose=False)
        self.assertEqual(done[1]["start"], 10)


if __name__ == "__main__":
    unittest.main()
