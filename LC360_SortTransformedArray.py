"""
Given a sorted array of integers nums and integer values a, b and c, apply a function
of the form f(x) = ax^2 + bx + c to each element x in the array.
The returned array must be in sorted order.
Expected time complexity: O(n)
"""
from typing import List


class Solution:
    def sortTransformedArray(self, nums: List[int], a: int, b: int, c: int) -> List[int]:
        """Two pointers from both ends. For a >= 0 the largest values are at the ends
        (fill result from the back); for a < 0 the smallest values are at the ends
        (fill from the front)."""
        f = lambda x: a * x * x + b * x + c
        n = len(nums)
        res = [0] * n
        left, right = 0, n - 1
        index = n - 1 if a >= 0 else 0
        while left <= right:
            fl, fr = f(nums[left]), f(nums[right])
            if a >= 0:
                if fl >= fr:
                    res[index] = fl
                    left += 1
                else:
                    res[index] = fr
                    right -= 1
                index -= 1
            else:
                if fl <= fr:
                    res[index] = fl
                    left += 1
                else:
                    res[index] = fr
                    right -= 1
                index += 1
        return res
