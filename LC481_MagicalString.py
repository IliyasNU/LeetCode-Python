class Solution:
    def magicalString(self, n: int) -> int:
        """Generate the magical string "122112122..." up to length n and count the 1s."""
        if n <= 0:
            return 0
        s = [1, 2, 2]
        cur = 2  # s[cur] tells how many times the next number is repeated
        while len(s) < n:
            nxt = 3 - s[-1]  # alternate between 1 and 2
            s.extend([nxt] * s[cur])
            cur += 1
        return s[:n].count(1)
