class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        #idea: window of size 2 to k 
        #move the right if window size < k and r is not at end
        #move left if right is not at end and window size is at k
        if k<1: return False
        l,r=0,k
        seen = set()
        for i in range(min(k+1,len(nums))):
            if nums[i] in seen: return True
            seen.add(nums[i])
        while r < len(nums)-1:
            seen.remove(nums[l])
            l+=1
            r+=1
            if nums[r] in seen: return True
            seen.add(nums[r])
        return False