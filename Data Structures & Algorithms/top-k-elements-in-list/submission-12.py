class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k == 0: return []
        
        numfreqmap = {}
        for n in nums:
            numfreqmap[n] = numfreqmap.get(n,0)+1
        freqmap = {}
        for key, v in numfreqmap.items():
            if v not in freqmap:
                freqmap[v] = []
            freqmap[v].append(key)
        counter = k
        n = len(nums)
        sol = []
        for offset in range(n):
            i = n-offset
            if i not in freqmap: continue
            contents = freqmap[i]
            for num in contents:
                if counter<=0: break
                sol.append(num)
                counter-=1
            if counter==0: break
        return sol

