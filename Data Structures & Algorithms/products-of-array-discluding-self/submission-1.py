class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #run a prefix and suffix accumulator
        prefs = [1]
        suffs = [1]
        n = len(nums)
        for i in range(1, n):
            prefs.append(prefs[i - 1] * nums[i - 1])
            suffs.append(suffs[i - 1] * nums[n - i])
        suffs.reverse()
        return [prefs[i] * suffs[i] for i in range(n)]

