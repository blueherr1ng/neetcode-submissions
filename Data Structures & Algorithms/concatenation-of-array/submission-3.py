class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = []
        for i in range(2*n):
            j = i
            if j >= n: j -= n
            res.append(nums[j])
        return res