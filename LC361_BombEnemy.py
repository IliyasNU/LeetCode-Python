from typing import List

"""
dp[i][j] = number of enemies killed by a bomb placed at empty cell (i, j).
Sweep each row left->right and right->left, each column top->bottom and bottom->top.
time complexity: O(4 * m * n), space complexity: O(m * n)
"""


class Solution:
    def maxKilledEnemies(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        dp = [[0] * cols for _ in range(rows)]

        def sweep(cells):
            cnt = 0
            for i, j in cells:
                if grid[i][j] == "E":
                    cnt += 1
                elif grid[i][j] == "W":
                    cnt = 0
                else:
                    dp[i][j] += cnt

        for i in range(rows):
            sweep([(i, j) for j in range(cols)])
            sweep([(i, j) for j in reversed(range(cols))])
        for j in range(cols):
            sweep([(i, j) for i in range(rows)])
            sweep([(i, j) for i in reversed(range(rows))])

        return max((dp[i][j] for i in range(rows) for j in range(cols) if grid[i][j] == "0"), default=0)
