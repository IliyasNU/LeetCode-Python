from functools import lru_cache


class Solution:
    def canWin(self, s: str) -> bool:
        """Recursion over all possible moves: the current player wins if there is a move
        after which the opponent cannot win. Memoized on the board string."""

        @lru_cache(maxsize=None)
        def check(board: str) -> bool:
            for i in range(len(board) - 1):
                if board[i] == board[i + 1] == "+":
                    if not check(board[:i] + "--" + board[i + 2:]):
                        return True
            return False

        return check(s)
