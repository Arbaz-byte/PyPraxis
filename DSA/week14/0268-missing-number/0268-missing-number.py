class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        if not nums or nums[0] != 0:
            return 0
            
        for i in range(len(nums)):
            if i < len(nums) - 1 and nums[i+1] - nums[i] != 1:
                return nums[i] + 1
        return len(nums)