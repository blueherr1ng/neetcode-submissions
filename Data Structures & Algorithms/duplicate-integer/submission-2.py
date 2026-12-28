class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numdict = set()
        for x in nums:
            if x in numdict: 
                return True
            numdict.add(x)
        return False