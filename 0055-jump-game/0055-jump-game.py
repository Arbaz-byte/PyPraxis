class Solution:
    def canJump(self, nums: list[int]) -> bool:
        # greedy 
        # Time complexity : O(n)
        # space complexity : O(1)

        n = len(nums)
        target = n-1 # start from end

        for i in range(n-1, -1, -1):
            max_jump = nums[i]
            if i + max_jump >= target:
                target = i
        return target == 0