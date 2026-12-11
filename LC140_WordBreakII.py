"""
LC140 Word Break II: backtracking + memoization, caching both successful and failed cases.
Run as a script for the interactive version of the original C++ program.
"""
from functools import lru_cache
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)
        max_len = max(map(len, words), default=0)

        @lru_cache(maxsize=None)  # caches both successful and failed (empty) results
        def helper(start: int) -> List[str]:
            if start == len(s):
                return [""]
            res = []
            for end in range(start + 1, min(len(s), start + max_len) + 1):
                word = s[start:end]
                if word in words:
                    for sub in helper(end):
                        res.append(word + (" " + sub if sub else ""))
            return res

        return helper(0)


if __name__ == "__main__":
    print("input dictionary words, end with 0")
    dictionary = []
    while True:
        w = input().strip()
        if w.startswith("0"):
            break
        dictionary.append(w)
    target = input("input target string: ").strip()
    result = Solution().wordBreak(target, dictionary)
    print("\n".join(result) if result else "no solution")
