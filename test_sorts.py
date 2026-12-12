import random
import unittest
from sorts import ALGORITHMS


class TestSorts(unittest.TestCase):
    def test_all_algorithms(self):
        cases = [[], [1], [2, 1], list(range(50)), list(range(50, 0, -1)),
                 [5] * 20, [random.randint(0, 10) for _ in range(200)],
                 random.sample(range(1000), 300)]
        for name, fn in ALGORITHMS.items():
            for c in cases:
                self.assertEqual(fn(c), sorted(c), msg=name)

    def test_input_not_mutated(self):
        data = [3, 1, 2]
        for fn in ALGORITHMS.values():
            fn(data)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
