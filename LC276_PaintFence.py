"""
Problem:
There is a fence with n posts, each post can be painted with one of the k colors.
You have to paint all the posts such that no more than two adjacent fence posts have the same color.
Return the total number of ways you can paint the fence.

remark1: "no more than two" means two is acceptable and 3 consecutive posts with same color is not.
remark2: The fence is a line, not a circle.
"""
from math import comb


class Solution:
    def numWays1(self, n: int, k: int) -> int:
        """Solution 1 - pure combinatorics.
        Among the n-1 transitions between neighbouring posts, choose p "same color"
        transitions, no two of them adjacent: C(n-p, p) ways. Every other transition
        has k-1 choices:
            sum over p of C(n-p, p) * (k-1)^(n-1-p),  result = k * sum
        (Python ints never overflow, so no special care is needed.)"""
        if n == 0 or k == 0:
            return 0
        total = sum(comb(n - p, p) * (k - 1) ** (n - 1 - p) for p in range(n // 2 + 1))
        return k * total

    def numWays(self, n: int, k: int) -> int:
        """Solution 2 - dynamic programming.
        diff = ways where post i and post i-1 have different colors
        same = ways where post i and post i-1 have the same color
            diff_i = (diff_{i-1} + same_{i-1}) * (k - 1)
            same_i = diff_{i-1}
        """
        if n == 0 or k == 0:
            return 0
        diff, same = k, 0
        for _ in range(1, n):
            diff, same = (diff + same) * (k - 1), diff
        return diff + same
