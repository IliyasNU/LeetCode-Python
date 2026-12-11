from bisect import bisect_left
from collections import defaultdict
from typing import List


class WordDistance:
    def __init__(self, words: List[str]):
        self.positions = defaultdict(list)
        for i, w in enumerate(words):
            self.positions[w].append(i)

    def shortest(self, word1: str, word2: str) -> int:
        """Time complexity O(m log n), m < n: binary-search each index of the
        shorter list in the longer one."""
        list1, list2 = self.positions[word1], self.positions[word2]
        if len(list1) < len(list2):
            list1, list2 = list2, list1
        res = float("inf")
        for target in list2:
            k = bisect_left(list1, target)
            if k < len(list1):
                res = min(res, abs(list1[k] - target))
            if k > 0:
                res = min(res, abs(target - list1[k - 1]))
        return res
