class Solution:
    def trap(self, height: List[int]) -> int:
        l, r, area = 0, len(height)-1, 0
        lmax, rmax = height[l], height[r]
        while l < r:
            if lmax < rmax:
                l+=1
                lmax = max(lmax,height[l])
                area+=lmax-height[l]
            else:
                r-=1
                rmax=max(rmax,height[r])
                area+=rmax-height[r]
        return area