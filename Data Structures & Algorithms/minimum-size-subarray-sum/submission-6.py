class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l,s,minsize=0,0,len(nums)+1
        for r in range(len(nums)):
            s+=nums[r]
            while s >= target:
                minsize = min(minsize, r-l+1)
                s-=nums[l]
                l+=1
        if minsize>len(nums): return 0
        return minsize
