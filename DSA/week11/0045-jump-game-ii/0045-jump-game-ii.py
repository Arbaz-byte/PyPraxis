class Solution:
    def jump(self, nums: list[int]) -> int:
        smallest = 0
        n = len(nums)

        end, far = 0, 0
        for i in range(n-1):
            far = max(far, i + nums[i])
            if end == i:
                smallest +=1 
                end = far
        return smallest

    # TC : O(n) and SC: O(1). -> greedy