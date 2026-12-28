class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freqmap = {}
        for k in nums:
            freqmap[k] = freqmap.get(k,0)+1
        threshold = len(nums)//2
        for num,freq in freqmap.items():
            if freq>threshold: return num
        return -1
