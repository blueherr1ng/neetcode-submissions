import heapq
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        pq=[]
        for a in arr:
            heapq.heappush(pq, (abs(a-x), a))
        res=[]
        for i in range(k):
            _, val = heapq.heappop(pq)
            res.append(val)
        res.sort()
        return res
            
        