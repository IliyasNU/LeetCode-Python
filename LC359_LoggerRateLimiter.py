class Logger:
    def __init__(self):
        self.last_printed = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        """Returns True if the message should be printed at the given timestamp (seconds),
        i.e. it was not printed within the last 10 seconds."""
        last = self.last_printed.get(message)
        if last is None or timestamp >= last + 10:
            self.last_printed[message] = timestamp
            return True
        return False
