class TicTacToe:
    def __init__(self, n: int):
        self.rows = [0] * n   # status of each row
        self.cols = [0] * n   # status of each column
        self.diag = 0         # status of diagonal
        self.anti_diag = 0    # status of anti-diagonal
        self.n = n            # dimension of the board

    def move(self, row: int, col: int, player: int) -> int:
        """Player 1 adds +1, player 2 adds -1. A line whose sum reaches +-n is filled by one player.
        Returns 0: no one wins, 1: player 1 wins, 2: player 2 wins."""
        delta = 1 if player == 1 else -1
        self.rows[row] += delta
        self.cols[col] += delta
        if row == col:
            self.diag += delta
        if row + col == self.n - 1:
            self.anti_diag += delta
        target = delta * self.n
        if target in (self.rows[row], self.cols[col], self.diag, self.anti_diag):
            return player
        return 0
