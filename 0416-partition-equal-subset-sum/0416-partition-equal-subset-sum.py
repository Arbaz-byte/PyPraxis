class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False # Odd length can't be partition equally 
        
        target = total // 2 # check for half if got this othere will be of same sum 
        dp = [False] * (target + 1)
        dp[0] = True # selecting no element

        for num in nums:
            for s in range(target, num - 1, -1):
                dp[s] = dp[s] or dp[s-num]
            if dp[target]:
                return True
        
        return dp[target]
    



        
        