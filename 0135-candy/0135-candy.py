class Solution:
    def candy(self, ratings: list[int]) -> int:

        num_candy = [1]*len(ratings)

        # Forward check
        for i in range(1, len(num_candy)):
            if ratings[i-1] < ratings[i]:
                num_candy[i] = num_candy[i-1] + 1
        
        # Backward Check
        for i in range(len(num_candy)-2, -1, -1):
            if ratings[i+1] < ratings[i]:
                num_candy[i] = max(num_candy[i], num_candy[i+1] + 1)
        
        return sum(num_candy)

        # Greey O(n) O(1)
        
