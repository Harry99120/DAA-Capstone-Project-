from typing import List, Tuple
from .models import ReliefItem


def knapsack_01(items: List[ReliefItem], capacity: int) -> Tuple[int, List[ReliefItem], List[List[int]]]:
    """Solve the 0/1 Knapsack problem with bottom-up DP.

    Each relief item can either be loaded once or not loaded.

    Time: O(nW)
    Space: O(nW)
    """
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = items[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if item.weight <= w:
                include = dp[i - 1][w - item.weight] + item.value
                if include > dp[i][w]:
                    dp[i][w] = include

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item = items[i - 1]
            selected.append(item)
            w -= item.weight

    selected.reverse()
    return dp[n][capacity], selected, dp
