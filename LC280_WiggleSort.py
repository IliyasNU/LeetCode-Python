from typing import List


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """Method 1: sort, then swap adjacent pairs (1,2), (3,4), ...  O(n log n)."""
        nums.sort()
        for i in range(1, len(nums) - 1, 2):
            nums[i], nums[i + 1] = nums[i + 1], nums[i]

    def wiggleSort2(self, nums: List[int]) -> None:
        """Method 2: one pass, O(n). Even index needs nums[i] <= nums[i+1], odd index needs >=."""
        for i in range(len(nums) - 1):
            need_ascend = i % 2 == 0
            if (need_ascend and nums[i] > nums[i + 1]) or (not need_ascend and nums[i] < nums[i + 1]):
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
