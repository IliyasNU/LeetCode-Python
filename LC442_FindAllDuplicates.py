from typing import List

"""
Traverse the array, use the value as an index and flip the sign of that element.
If it is already negative, the value has appeared before -> duplicate.
O(n) time and no extra space (besides the output).
"""


class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        res = []
        for x in nums:
            idx = abs(x) - 1
            if nums[idx] < 0:
                res.append(abs(x))
            else:
                nums[idx] = -nums[idx]
        return res
