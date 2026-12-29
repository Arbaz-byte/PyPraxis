class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[0] * (n+1) for _ in range(m+1)]

        for r in range(m):
            for c in range(n):
                if matrix[r][c] == "1":
                    dp[r][c] = 1 + min(dp[r-1][c], dp[r][c-1], dp[r-1][c-1])
        
        max_len = max(max(row) for row in dp)
        return max_len * max_len


        