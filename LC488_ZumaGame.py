from collections import Counter
from functools import lru_cache


class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        """Backtracking with memoization: try inserting a ball from hand at every
        position, collapse groups of >= 3, and recurse."""

        def simplify(b: str) -> str:
            """Remove any three or more same color in a row, repeatedly."""
            i = 0
            while i < len(b):
                j = i
                while j < len(b) and b[j] == b[i]:
                    j += 1
                if j - i >= 3:
                    return simplify(b[:i] + b[j:])
                i = j
            return b

        @lru_cache(maxsize=None)
        def dfs(b: str, h: str) -> int:
            if not b:
                return 0
            if not h:
                return -1
            best = float("inf")
            for i in range(len(b) + 1):
                for k, ball in enumerate(h):
                    if k > 0 and h[k] == h[k - 1]:
                        continue  # same ball, same result
                    # only insert next to a same-colored ball, or between two equal balls
                    if i < len(b) and b[i] == ball or (0 < i < len(b) and b[i - 1] == b[i] != ball):
                        nb = simplify(b[:i] + ball + b[i:])
                        r = dfs(nb, h[:k] + h[k + 1:])
                        if r >= 0:
                            best = min(best, r + 1)
            return -1 if best == float("inf") else best

        return dfs(board, "".join(sorted(hand)))
