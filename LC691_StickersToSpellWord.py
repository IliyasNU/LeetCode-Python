from collections import Counter
from functools import lru_cache
from typing import List


class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        """DFS + memo on the remaining target letters (as a sorted string).
        Only try stickers containing the first remaining letter - this prunes
        the search without losing optimal answers."""
        sticker_counts = [Counter(s) for s in stickers]

        @lru_cache(maxsize=None)
        def dfs(remaining: str) -> int:
            if not remaining:
                return 0
            need = Counter(remaining)
            best = float("inf")
            for sc in sticker_counts:
                if remaining[0] not in sc:
                    continue
                left = need - sc
                rest = "".join(ch * cnt for ch, cnt in sorted(left.items()))
                best = min(best, 1 + dfs(rest))
            return best

        res = dfs("".join(sorted(target)))
        return -1 if res == float("inf") else res
