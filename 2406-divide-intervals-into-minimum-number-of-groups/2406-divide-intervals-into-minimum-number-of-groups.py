class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        start, end = [], []

        # Add start and end values in intervals 
        for l, r in intervals:
            start.append(l)
            end.append(r)
        
        # Sort the array
        start.sort() ; end.sort()

        # Count the groupt
        i=j=0 
        groups = 0
        while i < len(intervals):
            if start[i] <= end[j]:
                i += 1
            else:
                j += 1 
            groups = max(groups, i-j)
        return groups

        # Greedy O(nlogn)