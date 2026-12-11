class Solution:
    PAIRS = {"0": "0", "1": "1", "8": "8", "6": "9", "9": "6"}

    def isStrobogrammatic(self, num: str) -> bool:
        left, right = 0, len(num) - 1
        while left <= right:
            ch1, ch2 = num[left], num[right]
            if ch1 not in self.PAIRS or self.PAIRS[ch1] != ch2:
                return False
            left += 1
            right -= 1
        return True
