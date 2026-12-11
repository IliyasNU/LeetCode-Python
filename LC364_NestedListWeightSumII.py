from typing import List

from nested_integer import NestedInteger

"""Use BFS to traverse the nested list level by level; deeper levels get smaller weights."""


class Solution:
    def depthSumInverse(self, nestedList: List[NestedInteger]) -> int:
        level_sums = []
        cur = nestedList
        while cur:
            nxt = []
            total = 0
            for ni in cur:
                if ni.isInteger():
                    total += ni.getInteger()
                else:
                    nxt.extend(ni.getList())
            level_sums.append(total)
            cur = nxt
        depth = len(level_sums)
        return sum(s * (depth - i) for i, s in enumerate(level_sums))
