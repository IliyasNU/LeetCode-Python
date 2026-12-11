class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        """Sliding window; `last` records the last index of each character in the window.
        When a new character arrives and the window is full, the character with the
        smallest last index is removed and the window starts right after it."""
        if not s or k == 0:
            return 0
        last = {}
        res = start = 0
        for i, ch in enumerate(s):
            if ch not in last and len(last) == k:
                res = max(res, i - start)
                drop = min(last, key=last.get)
                start = last.pop(drop) + 1
            last[ch] = i
        return max(res, len(s) - start)
