class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        """Sliding window; `last` remembers the last index of each char in the window
        (the Java version used a HashMap + TreeMap for the same purpose)."""
        if not s:
            return 0
        last = {}
        res = start = 0
        for i, ch in enumerate(s):
            if ch not in last and len(last) == 2:
                # new character and window is full: drop the char whose last index is smallest
                res = max(res, i - start)
                drop = min(last, key=last.get)
                start = last.pop(drop) + 1
            last[ch] = i
        # the last substring may not have updated res
        return max(res, len(s) - start)
