class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        def binsearch(t, start, end):
            while start <= end:
                mid = start + (end - start)//2
                if numbers[mid] == t:
                    return mid
                elif numbers[mid] < t: 
                    start = mid+1 
                else: 
                    end = mid-1
            return -1
        
        n = len(numbers)
        for i in range(n):
            x = binsearch(target - numbers[i], i+1, n-1)
            if x == -1 or x == i: continue
            return [i+1, x+1]
        return [-1,-1]
