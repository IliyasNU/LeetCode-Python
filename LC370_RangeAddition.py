from typing import List


class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        res = [0] * length
        for start, end, val in updates:  # only start and end + 1 need to be updated
            res[start] += val            # increment val from start element
            if end + 1 < length:
                res[end + 1] -= val      # cancel it from (end + 1) element
        cur = 0
        for i in range(length):          # prefix sum applies all updates
            cur += res[i]
            res[i] = cur
        return res
