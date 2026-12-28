class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        tmax, cmax = nums[0],0
        for n in nums:
            if cmax<0:cmax=0
            cmax+=n
            tmax = max(cmax,tmax)
        return tmax