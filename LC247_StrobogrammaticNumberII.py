from typing import List

"""Use recursion: build numbers of length n by wrapping numbers of length n - 2."""


class Solution:
    def findStrobogrammatic(self, n: int) -> List[str]:
        if n == 0:
            return []
        return self.helper(n, outermost=True)

    def helper(self, n: int, outermost: bool = False) -> List[str]:
        if n == 0:
            return [""]
        if n == 1:
            return ["0", "1", "8"]
        res = []
        for s in self.helper(n - 2):
            if not outermost:  # leading zeros are only allowed inside
                res.append("0" + s + "0")
            res.append("1" + s + "1")
            res.append("8" + s + "8")
            res.append("6" + s + "9")
            res.append("9" + s + "6")
        return res
