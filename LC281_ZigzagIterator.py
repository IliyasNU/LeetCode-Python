from typing import List


class ZigzagIterator:
    def __init__(self, v1: List[int], v2: List[int]):
        self.v1, self.v2 = v1, v2
        self.p1 = self.p2 = 0

    def next(self) -> int:
        # take from v1 unless v1 is exhausted or it is v2's turn
        if self.p1 < len(self.v1) and (self.p2 >= len(self.v2) or self.p1 <= self.p2):
            res = self.v1[self.p1]
            self.p1 += 1
        else:
            res = self.v2[self.p2]
            self.p2 += 1
        return res

    def hasNext(self) -> bool:
        return self.p1 < len(self.v1) or self.p2 < len(self.v2)
