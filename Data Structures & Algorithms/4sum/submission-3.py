class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        n,i,sols = len(nums),0,[]
        nums.sort()
        #loop 1 (first elem)
        while i<n:
            t1, j, nsols =target-nums[i], i+1, len(sols)

            #loop 2 (second elem)
            while j<n:
                #sorted 2sum (thrid and fourth elem)
                t2=t1-nums[j]
                t2,l,r = t1-nums[j], j+1,n-1
                while l<r:
                    if nums[l]+nums[r]==t2:
                        sols.append([nums[i],nums[j],nums[l],nums[r]])
                        s,e = nums[l],nums[r]
                        while l<r and nums[l]==s:
                            l+=1
                        while l<r and nums[r]==e:
                            r-=1
                    elif nums[l]+nums[r]<t2: 
                        l+=1
                    else: 
                        r-=1
                #skip dupes
                tmp2 = nums[j]
                while j < n and nums[j]==tmp2: j+=1
            
            #skip dupes
            tmp=nums[i]
            while i<n and nums[i]==tmp: i+=1
        
        return sols
                        