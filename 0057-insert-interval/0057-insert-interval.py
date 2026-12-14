class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        start , end = newInterval[0], newInterval[-1]
        sol = []
        for inter in intervals:
            if inter[0] <= end and inter[1] >= start:
                start = min(inter[0], start)
                end = max(inter[1], end)
    
        sol = [inter for inter in intervals if inter[1] < start or inter[0] > end] + [[start, end]]
        sol.sort()
        return sol



        