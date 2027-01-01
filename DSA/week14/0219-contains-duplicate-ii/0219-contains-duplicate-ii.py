class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        hasmap = {}
        for i in range(len(nums)):
            if nums[i] in hasmap and abs(i - hasmap[nums[i]]) <= k:
                return True 
            else:
                hasmap[nums[i]] = i
        return False 