from typing import List

"""
Given an array of n integers nums and a target, find the number of index triplets i, j, k
with 0 <= i < j < k < n that satisfy the condition nums[i] + nums[j] + nums[k] < target.
"""


class Solution:
    def threeSumSmaller(self, nums: List[int], target: int) -> int:
        """Sort + two pointers: O(n log n) + O(n^2)."""
        nums = sorted(nums)
        count = 0
        n = len(nums)
        for i in range(n - 2):
            left, right = i + 1, n - 1
            while left < right:
                if nums[i] + nums[left] + nums[right] < target:
                    count += right - left
                    left += 1
                else:
                    right -= 1
        return count

    def threeSumSmallerHashMap(self, nums: List[int], target: int) -> int:
        """Original approach: count pair sums seen so far in a hash map."""
        if len(nums) < 3:
            return 0
        pair_sums = {nums[0] + nums[1]: 1}
        res = 0
        for i in range(2, len(nums)):
            for s, c in pair_sums.items():
                if s + nums[i] < target:
                    res += c
            for j in range(i):
                two = nums[i] + nums[j]
                pair_sums[two] = pair_sums.get(two, 0) + 1
        return res
