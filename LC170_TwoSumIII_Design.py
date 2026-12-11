class TwoSum:
    def __init__(self):
        self.count = {}

    def add(self, number: int) -> None:
        """Add the number to an internal data structure (count is capped at 2)."""
        self.count[number] = 2 if number in self.count else 1

    def find(self, value: int) -> bool:
        """Find if there exists any pair of numbers whose sum is equal to the value."""
        for num in self.count:
            other = value - num
            if other in self.count and (other != num or self.count[num] == 2):
                return True
        return False
