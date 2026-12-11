from math import isqrt
from typing import List


class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        """Start from floor(sqrt(area)) and walk down to the first divisor: W <= L and L - W minimal."""
        w = isqrt(area)
        while area % w:
            w -= 1
        return [area // w, w]
