from typing import List


class Solution:
    def isReflected(self, points: List[List[int]]) -> bool:
        """The reflection line must be x = (min_x + max_x) / 2; every point (x, y)
        must have its mirror (min_x + max_x - x, y) in the set."""
        if not points:
            return True
        pts = {(x, y) for x, y in points}
        s = min(x for x, _ in pts) + max(x for x, _ in pts)
        return all((s - x, y) in pts for x, y in pts)
