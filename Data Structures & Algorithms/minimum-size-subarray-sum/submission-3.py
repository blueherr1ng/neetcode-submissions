class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l=0
        s=0
        minsize, size = len(nums)+1,0
        for r in range(len(nums)):
            s+=nums[r]
            if s>=target:
                minsize = min(minsize, r-l+1)
                while s >= target:
                    minsize = min(minsize, r-l+1)
                    s-=nums[l]
                    l+=1
        
        if minsize>len(nums): return 0
        return minsize
