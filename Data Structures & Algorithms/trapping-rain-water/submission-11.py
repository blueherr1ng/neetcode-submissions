class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        #get max pref scan, max suf scan
        pre, suf = [0]*n,[0]*n
        #3, 0, 2
        #pre: 3, 3, 3
        #suf: 
        pre = list(accumulate(height, max))
        suf = list(accumulate(height[::-1],max))
        suf.reverse()
        # for i in range(n):
        #     pre[i] = height[i]
        #     suf[n-i-1] = height[n-i-1]
        #     if i > 0: 
        #         pre[i] = max(pre[i-1], pre[i])
        #         suf[n-i-1] = max(suf[n-i], suf[n-i-1])
        #for each consecutive pair of intervals:
        #if the current height is less than the max pref and max suf
        # add the area of that section to the total area
        area = 0
        for i in range(n-1):
            area+=max(0, min(pre[i],suf[i])-height[i])
        return area


