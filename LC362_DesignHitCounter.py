from collections import deque


class HitCounter:
    def __init__(self):
        self.hits = deque()  # [timestamp, count], timestamps are non-decreasing
        self.count = 0

    def _evict(self, timestamp: int) -> None:
        while self.hits and self.hits[0][0] <= timestamp - 300:
            self.count -= self.hits.popleft()[1]

    def hit(self, timestamp: int) -> None:
        """Record a hit at the given timestamp (seconds granularity)."""
        if self.hits and self.hits[-1][0] == timestamp:
            self.hits[-1][1] += 1
        else:
            self.hits.append([timestamp, 1])
        self.count += 1
        self._evict(timestamp)

    def getHits(self, timestamp: int) -> int:
        """Return the number of hits in the past 5 minutes."""
        self._evict(timestamp)
        return self.count
