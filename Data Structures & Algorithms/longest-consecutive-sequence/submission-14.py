class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<=1: return len(nums)
        
        nset = set()
        for n in nums:
            nset.add(n)
        
        cmax,tmax=1,1
        for n in nset:
            if n-1 not in nset: 
                t = n+1
                while t in nset:
                    cmax+=1
                    t+=1
                tmax = max(cmax,tmax)
                cmax = 1
        return tmax