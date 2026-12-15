class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        if not intervals:
            return 0
        
        intervals.sort()
        remove = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prevEnd: # non-overlaping 
                prevEnd = end
            else:
                remove += 1
                prevEnd = min(prevEnd, end)
        return remove 
        # Greedy O(nlogn) O(1)
        