from typing import List

from nested_integer import NestedInteger


class Solution:
    def depthSum(self, nestedList: List[NestedInteger]) -> int:
        return self.compute(nestedList, 1)

    def compute(self, nestedList: List[NestedInteger], depth: int) -> int:
        res = 0
        for ni in nestedList:
            if ni.isInteger():
                res += ni.getInteger() * depth
            else:
                res += self.compute(ni.getList(), depth + 1)
        return res
