from typing import List

"""
Dynamic programming. For the i-th house:
    the accumulative cost of red is based on previous blue and green;
    the accumulative cost of green is based on previous blue and red;
    the accumulative cost of blue is based on previous red and green.
"""


class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        if not costs:
            return 0
        r, g, b = costs[0]
        for cr, cg, cb in costs[1:]:
            r, g, b = min(g, b) + cr, min(r, b) + cg, min(r, g) + cb
        return min(r, g, b)
