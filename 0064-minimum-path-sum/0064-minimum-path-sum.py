class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[0]* n for _ in range(m)]

        dp[0][0] = grid[0][0]
        for r in range(m):
            for c in range(n):
                if r == c == 0:
                    continue
                if r==0 and c != 0:
                    dp[r][c] = grid[r][c] + dp[r][c-1]
                elif r != 0 and c == 0:
                    dp[r][c] = grid[r][c] + dp[r-1][c]
                else:
                    dp[r][c] = grid[r][c] +  min(dp[r][c-1], dp[r-1][c])
        return dp[m-1][n-1]


