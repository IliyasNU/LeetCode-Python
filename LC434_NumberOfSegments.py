class Solution:
    def countSegments(self, s: str) -> int:
        # str.split() with no arguments splits on any run of whitespace and drops empty parts
        return len(s.split())
