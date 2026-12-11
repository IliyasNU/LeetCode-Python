from collections import Counter
from typing import List

"""BFS over the array: `cur` maps each reachable sum to the number of ways to reach it."""


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cur = Counter({0: 1})
        for x in nums:
            nxt = Counter()
            for s, ways in cur.items():
                nxt[s + x] += ways
                nxt[s - x] += ways
            cur = nxt
        return cur[target]
