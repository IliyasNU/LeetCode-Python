from typing import List

"""Backtracking."""


class Solution:
    def getFactors(self, n: int) -> List[List[int]]:
        res: List[List[int]] = []

        def helper(sol: List[int], value: int, prev: int) -> None:
            if value == 1:
                if len(sol) > 1:
                    res.append(sol[:])
                return
            i = prev
            while i <= value:
                if value % i == 0:
                    sol.append(i)
                    helper(sol, value // i, i)
                    sol.pop()
                i += 1

        helper([], n, 2)
        return res
