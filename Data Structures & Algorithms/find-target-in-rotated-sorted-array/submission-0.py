class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #find the pivot. check if the number is after or before the pivot
        #and then binsearch the appropriate half
        n = len(nums)
        lo, hi = 0, n-1
        while lo < hi:
            mid = lo + (hi-lo)//2
            if nums[mid]>nums[hi]: 
                lo=mid+1
            else: 
                hi=mid
        pivot = lo
        min_num, max_num = nums[pivot], nums[pivot-1]
        #check if the number is even within range
        if target < min_num or target > max_num: 
            return -1
        #binary search
        def binary_search(lo, hi, t):
            while lo <= hi:
                mid = lo + (hi-lo)//2
                if nums[mid]==t: return mid
                elif nums[mid]<t: lo = mid+1
                else: hi = mid-1
            return -1
        #otw determine the range to search for the elem in (pre or post)
        #no pivot (pivot at 0)
        if pivot == 0: return binary_search(0, n-1, target)
        else:
            start, end = pivot, n-1
            if target >= nums[0]: 
                start, end = 0, pivot-1
            return binary_search(start, end, target)