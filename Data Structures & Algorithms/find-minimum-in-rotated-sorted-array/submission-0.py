class Solution:
    def findMin(self, nums: List[int]) -> int:
        #binsearch for the pivot? binsearch for which index decrements
        #and return it? i.e. where the 
        # num at last index is greater than cur num

        #trivial O(n) solution:
        return min(nums)
