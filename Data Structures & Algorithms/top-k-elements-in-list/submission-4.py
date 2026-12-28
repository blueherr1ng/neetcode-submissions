class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap = {}
        for n in nums:
            freqmap[n] = freqmap.get(n, 0) +1
        freqlist = []
        for num, freq in freqmap.items():
            freqlist.append([freq,num])
        freqlist.sort()

        solutions = []
        offset = 0
        n = len(freqlist)
        while k-offset > 0:
            solutions.append(freqlist[n-1-offset][1])
            offset+=1
        return solutions        