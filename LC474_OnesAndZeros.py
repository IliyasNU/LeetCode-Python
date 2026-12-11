from typing import List

"""
Dynamic programming (0/1 knapsack with two capacities).
m -- number of 0s available, n -- number of 1s available.
dp[j][k] = max number of strings using at most j zeros and k ones.
"""


class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for s in strs:
            zeros, ones = s.count("0"), s.count("1")
            # iterate backwards so every string is used at most once
            for j in range(m, zeros - 1, -1):
                for k in range(n, ones - 1, -1):
                    dp[j][k] = max(dp[j][k], 1 + dp[j - zeros][k - ones])
        return dp[m][n]
