class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #current, left advance, or right advance is best
        start = 0
        end = len(heights)-1
        totmax = 0
        while start < end: 
            hs = heights[start]
            he = heights[end]
            curmax = (end - start) * min(hs, he)
            totmax = max(curmax, totmax)
            if hs<he: start+=1
            else: end-=1
        return totmax