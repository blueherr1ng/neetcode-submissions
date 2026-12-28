class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diffs = {}
        #hash the difference to the target
        #if a number comes up with a value in the diffs dict
        #then a past num and this one can sum to target
        for i in range(len(nums)):
            #if the current number is not a key in diffs
            if not nums[i] in diffs:
                #insert the index as value, diff as key
                diffs[target-nums[i]] = i
            else:
                #retreive index (key is nums[i]) oops
                return [diffs[nums[i]], i]
        #should not reach
        return []