class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # run twosum ~n times , helper sorted 2sum function appends if a solution is found
        # compile into a list
        # use a sorted list to detect duplicates
        triplets = []
        n = len(nums)

        nums.sort()
        for i in range(n):
            if i != 0 and nums[i-1] == nums[i]: continue

            #sorted twosum
            target = 0-nums[i]
            start = i+1 
            end = n-1
            while start < end:
                if nums[start]+nums[end] == target:
                    triplets.append([nums[i], nums[start], nums[end]])
                    s = nums[start]
                    e = nums[end]
                    while nums[start]==s and start < end: 
                        start += 1
                    while nums[end]==e and start < end: 
                        end -= 1
                elif nums[start]+nums[end] < target:
                    start += 1
                else:
                    end -= 1

        return triplets
        