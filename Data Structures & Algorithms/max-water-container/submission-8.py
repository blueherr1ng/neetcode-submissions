class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #current, left advance, or right advance is best
        start,end = 0,len(heights)-1
        res = 0
        while start < end: 
            hs = heights[start]
            he = heights[end]
            curmax = (end - start) * min(hs, he)
            res = max(curmax, res)
            if hs<=he: start+=1
            else: end-=1
        return res