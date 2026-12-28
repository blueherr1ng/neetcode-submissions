class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #current, left advance, or right advance is best
        n = len(heights)
        start = 0
        end = n-1
        totmax = 0
        while start < end: 
            curmax = (end - start) * min(heights[end], heights[start])
            totmax = max(curmax, totmax)
            if heights[start]<heights[end]:
                start+=1
            else:
                end-=1
        return totmax