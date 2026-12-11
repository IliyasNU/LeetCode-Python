import heapq
from typing import List


class Solution:
    def minCostII(self, costs: List[List[int]]) -> int:
        """Keep only the two smallest accumulated costs (value, color) of the previous house."""
        if not costs or not costs[0]:
            return 0
        k = len(costs[0])
        if k == 1:  # only one color
            return costs[0][0] if len(costs) == 1 else 0
        min_two = heapq.nsmallest(2, ((c, i) for i, c in enumerate(costs[0])))
        for row in costs[1:]:
            (m1, idx1), (m2, _) = min_two
            cur = ((c + (m2 if i == idx1 else m1), i) for i, c in enumerate(row))
            min_two = heapq.nsmallest(2, cur)
        return min_two[0][0]
