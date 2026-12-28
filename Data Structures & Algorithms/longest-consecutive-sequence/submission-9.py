class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #naive
        if len(nums) <= 1: return len(nums)
        nset = set()
        for n in nums:
            nset.add(n)
        nset_list = sorted(list(nset))
        cmax, tmax = 1,1
        for i in range(len(nset)-1):
            if nset_list[i]+1 == nset_list[i+1]:
                cmax+=1
                tmax = max(cmax,tmax)
            else:
                cmax=1
                tmax = max(cmax,tmax)
        return tmax
