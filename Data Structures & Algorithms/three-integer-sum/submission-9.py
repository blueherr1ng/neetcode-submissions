class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        triplets = []
        for i in range(n):
            if i != 0 and nums[i-1] == nums[i]: continue
            t = 0-nums[i]
            l,r = i+1,n-1
            while l<r:
                if nums[l]+nums[r]==t:
                    triplets.append([-t,nums[l],nums[r]])
                    s,e = nums[l],nums[r]
                    while nums[l]==s and l < r: 
                        l += 1
                    while nums[r]==e and l < r: 
                        r -= 1
                elif nums[l]+nums[r]<t:
                    l+=1
                else:
                    r-=1
        return triplets
                