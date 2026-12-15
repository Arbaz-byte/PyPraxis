class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        intervals.sort(key=lambda x : x[1]) # sort with end value 
        kept = 0
        prevEnd = float("-inf")

        for start, end in intervals:
            if start >= prevEnd: # non-overlaping
                kept += 1
                prevEnd = end
          
        return len(intervals) - kept
        # Greedy O(nlogn) O(1)
        