import random


def insertion_sort(arr):
    a = list(arr)
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr):
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    left, right = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out


def quick_sort(arr):
    """Randomized quicksort with 3-way partition (safe on sorted/reversed/duplicates)."""
    a = list(arr)

    def qs(lo, hi):
        while lo < hi:
            pivot = a[random.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if a[i] < pivot:
                    a[lt], a[i] = a[i], a[lt]; lt += 1; i += 1
                elif a[i] > pivot:
                    a[i], a[gt] = a[gt], a[i]; gt -= 1
                else:
                    i += 1
            # recurse on the smaller side, loop on the larger (O(log n) stack)
            if lt - lo < hi - gt:
                qs(lo, lt - 1); lo = gt + 1
            else:
                qs(gt + 1, hi); hi = lt - 1

    qs(0, len(a) - 1)
    return a


def python_sorted(arr):
    return sorted(arr)


ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "python sorted()": python_sorted,
}
