class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n<=1: return nums
        p = nums[n//2]
        lt = [v for v in nums if v < p]
        eq = [v for v in nums if v == p]
        gt = [v for v in nums if v > p]
        return self.sortArray(lt) + eq + self.sortArray(gt) 