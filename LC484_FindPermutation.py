from typing import List


class Solution:
    def findPermutation(self, s: str) -> List[int]:
        """Start from the ascending array [1..n+1] (lexicographically smallest) and
        reverse every block that covers a run of consecutive 'D'."""
        res = list(range(1, len(s) + 2))
        i = 0
        while i < len(s):
            if s[i] == "D":
                left = i
                while i < len(s) and s[i] == "D":
                    i += 1
                res[left:i + 1] = res[left:i + 1][::-1]
            else:
                i += 1
        return res
