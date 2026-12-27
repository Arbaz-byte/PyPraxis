class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[float('inf')] * (len(word2) + 1 ) for _ in range(len(word1) + 1)]

        # Right column (row)
        for i in range(len(word1) + 1):
            dp[i][len(word2)] = len(word1) - i
        
        # Bottom row (column)
        for j in range(len(word2) + 1):
            dp[len(word1)][j] = len(word2) - j
        
        # Bottom Up DP
        for i in range(len(word1) - 1, -1, -1):
            for j in range(len(word2) - 1, -1, -1):
                if word1[i] == word2[j]: # If char is same , no operation move to next word
                    dp[i][j] = dp[i+1][j+1] 
                else:                 # Insert      Delete     Replace.    Selecting min operation 
                    dp[i][j] = 1 + min(dp[i][j+1], dp[i+1][j], dp[i+1][j+1])
        return dp[0][0]



        
