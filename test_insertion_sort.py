import random
import unittest
from insertion_sort import insertion_sort, merge_sort


class TestInsertionSort(unittest.TestCase):
    def test_sorts_correctly(self):
        for _ in range(200):
            data = [random.randint(-50, 50) for _ in range(random.randint(0, 40))]
            self.assertEqual(insertion_sort(data)[0], sorted(data))

    def test_reverse_4(self):          # worked example from the answer key
        _, c, s = insertion_sort([4, 3, 2, 1])
        self.assertEqual((c, s), (6, 6))

    def test_sorted_4(self):
        _, c, s = insertion_sort([1, 2, 3, 4])
        self.assertEqual((c, s), (3, 0))

    def test_shifts_formula(self):
        n = 50
        self.assertEqual(insertion_sort(list(range(n, 0, -1)))[2], n * (n - 1) // 2)

    def test_merge_sort(self):
        data = [random.random() for _ in range(300)]
        self.assertEqual(merge_sort(data), sorted(data))


if __name__ == "__main__":
    unittest.main()
