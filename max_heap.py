class MaxHeap:
    """Array-based binary max-heap. Items are (priority, payload) compared by priority,
    ties broken by insertion order (FIFO) so equal-priority tasks stay fair."""

    def __init__(self):
        self._a = []
        self._counter = 0

    def __len__(self):
        return len(self._a)

    def is_empty(self):
        return not self._a

    def _key(self, i):
        prio, order, _ = self._a[i]
        return (prio, -order)          # higher priority first, then earlier insert

    def insert(self, priority, item):                       # O(log n)
        self._a.append((priority, self._counter, item))
        self._counter += 1
        self._sift_up(len(self._a) - 1)

    def peek(self):                                         # O(1)
        if not self._a:
            raise IndexError("peek from empty heap")
        prio, _, item = self._a[0]
        return prio, item

    def extract_max(self):                                  # O(log n)
        if not self._a:
            raise IndexError("extract from empty heap")
        top = self._a[0]
        last = self._a.pop()
        if self._a:
            self._a[0] = last
            self._sift_down(0)
        return top[0], top[2]

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._key(i) > self._key(parent):
                self._a[i], self._a[parent] = self._a[parent], self._a[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        n = len(self._a)
        while True:
            l, r, largest = 2 * i + 1, 2 * i + 2, i
            if l < n and self._key(l) > self._key(largest):
                largest = l
            if r < n and self._key(r) > self._key(largest):
                largest = r
            if largest == i:
                return
            self._a[i], self._a[largest] = self._a[largest], self._a[i]
            i = largest
