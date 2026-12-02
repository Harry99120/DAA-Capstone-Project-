from typing import List
from .models import ReliefItem


def merge_sort(items: List[ReliefItem]) -> List[ReliefItem]:
    """Merge Sort.

    Time: O(n log n)
    Extra space: O(n)
    """
    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i].priority_key() <= right[j].priority_key():
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
